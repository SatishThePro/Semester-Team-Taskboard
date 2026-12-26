import json
import tempfile
import unittest
from io import BytesIO
from pathlib import Path
from wsgiref.util import setup_testing_defaults
from server import create_app


class TeamAPITest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "team.db"
        self.app = create_app(self.path)

    def tearDown(self):
        self.temp.cleanup()

    def call(self, method, path, body=None, query=""):
        env = {}
        setup_testing_defaults(env)
        data = json.dumps(body).encode() if body is not None else b""
        env.update(REQUEST_METHOD=method, PATH_INFO=path, QUERY_STRING=query,
                   CONTENT_LENGTH=str(len(data)))
        env["wsgi.input"] = BytesIO(data)
        status = []
        result = b"".join(self.app(env, lambda s, h: status.append(s)))
        return int(status[0].split()[0]), json.loads(result)

    def test_team_workflow(self):
        status, task = self.call("POST", "/api/tasks", {"title":"Report", "assignee":"Satish", "priority":"HIGH"})
        self.assertEqual(status, 201)
        self.call("POST", "/api/tasks", {"title":"Slides", "assignee":"Aayrish"})
        self.assertEqual(len(self.call("GET", "/api/tasks", query="assignee=Satish")[1]), 1)
        self.assertEqual(len(self.call("GET", "/api/tasks", query="search=slide")[1]), 1)
        self.assertEqual(len(self.call("GET", "/api/tasks", query="priority=HIGH")[1]), 1)
        url = "/api/tasks/" + str(task["id"])
        self.assertEqual(self.call("PUT", url, {"title":"Report", "status":"DONE", "priority":"HIGH"})[0], 200)
        self.assertEqual(self.call("GET", "/api/summary")[1], {"total":2, "OPEN":1, "IN_PROGRESS":0, "DONE":1})
        self.app = create_app(self.path)
        self.assertEqual(self.call("GET", url)[1]["status"], "DONE")
        self.assertEqual(self.call("DELETE", url)[0], 200)
        self.assertEqual(self.call("GET", url)[0], 404)

    def test_invalid_input(self):
        self.assertEqual(self.call("POST", "/api/tasks", {"title":""})[0], 400)
        self.assertEqual(self.call("POST", "/api/tasks", {"title":"x", "priority":"BAD"})[0], 400)


if __name__ == "__main__":
    unittest.main()
