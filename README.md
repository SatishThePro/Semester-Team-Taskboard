# Team Taskboard — semester project

## Team

- Satish Thakur (78985): backend starter, REST API, database and backend testing.
- Aayrish Sandhu (78986): planned frontend development, workflow, testing and documentation. Actual contributions must be updated once completed.

## Purpose

A shared student task board where team members manage responsibilities, due dates, priorities and progress. This is a new project that adapts the independent REST assignment's task storage and API. It does not need the partner API to function.

## Architecture

```mermaid
flowchart LR
    U[Team members] --> UI[Web frontend HTML CSS JavaScript]
    UI -->|HTTP and JSON| API[Python REST backend]
    API --> DB[(SQLite locally / PostgreSQL if deployed)]
```

The tasks table contains id, title, status, priority, assignee, and due_date.

## Run locally

Requires Python 3.10+ and a browser. No extra packages required.

```powershell
python server.py
```

Open http://localhost:8000. Create, edit and delete example tasks. Data persists in tasks.db. For a different local port set `$env:PORT = "8002"` before running.

## REST contract

| Method | Path | Purpose |
|---|---|---|
| GET | /api/tasks | All tasks |
| GET | /api/tasks?status=OPEN | Filter by status |
| GET | /api/tasks?priority=HIGH | Filter by priority |
| GET | /api/tasks?assignee=Satish | Filter by assignee |
| GET | /api/tasks?search=report | Search title |
| GET | /api/tasks/1 | Read one task |
| POST | /api/tasks | Create |
| PUT | /api/tasks/1 | Update |
| DELETE | /api/tasks/1 | Delete |
| GET | /api/summary | Total and status counts |

```json
{"title":"Prepare report","status":"OPEN","priority":"HIGH","assignee":"Satish","due_date":"2027-01-02"}
```

Allowed status: OPEN, IN_PROGRESS, DONE. Allowed priority: LOW, MEDIUM, HIGH. Empty assignee and due date are accepted. Invalid input returns HTTP 400; absent IDs return HTTP 404. A valid POST returns HTTP 201 and the saved record.

## Testing

```powershell
python -m unittest -v test_api
```

## Aayrish's real contribution

The bundled UI is a runnable starter for backend verification. Aayrish should independently improve the UI with search, status/priority filters, summary counts, responsive layout and an appropriate team workflow. Frontend fetch requests should use the existing endpoints. Commit the work on a branch and open a Pull Request in the shared repository. Satish should review and merge it after testing. Document only the work each person actually performed.

## Completion checklist

- [ ] Shared GitHub repository created, team members invited, real commits and PRs present.
- [ ] Frontend improvements integrated and reviewed.
- [ ] Add actual browser screenshots and demo link or agree on reproducible local demonstration.
- [ ] For high grades, deploy with durable storage as described below, add public URL and prepare individual defence.
- [ ] Record actual contributions and submit shared repository in Platon.

## Optional public deployment

On a Linux Python host, install `requirements.txt` and launch `gunicorn --bind 0.0.0.0:$PORT wsgi:app`. Use a private DATABASE_URL for persistent PostgreSQL or durable SQLite storage. Do not commit credentials. This is an unauthenticated demo, so use only synthetic task data.

Public deployment URL: pending/not deployed.
