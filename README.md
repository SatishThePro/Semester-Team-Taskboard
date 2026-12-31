# Team Taskboard - Semester Project

## Project Links

- Live application: https://semester-team-taskboard.onrender.com
- GitHub repository: https://github.com/SatishThePro/Semester-Team-Taskboard

## Team Members and Contributions

### Satish Thakur (78985)
- Python backend and REST API
- Database integration and validation
- Backend testing
- Repository management and pull request review
- Cloud deployment and final integration testing

### Aayrish Sandhu (78986)
- Responsive HTML, CSS and JavaScript frontend
- Kanban board and task management interface
- REST API integration
- Search, filtering and dashboard statistics
- Frontend testing and pull request submission

## Project Overview

Team Taskboard is a collaborative web application for managing tasks, responsibilities, priorities, deadlines and project progress.

## Features

- Create, view, edit and delete tasks
- Task assignments and deadlines
- Status and priority management
- Search and filtering
- Task statistics
- Persistent database storage
- Responsive Kanban dashboard

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python |
| Local database | SQLite |
| Production database | Neon PostgreSQL |
| Hosting | Render |
| Version control | Git and GitHub |

## Architecture

```mermaid
flowchart LR
    U[Users] --> UI[Web frontend]
    UI -->|HTTP and JSON| API[Python REST API]
    API --> DB[(SQLite / PostgreSQL)]
```

## Local Setup

Requires Python 3.11 or newer.

```bash
git clone https://github.com/SatishThePro/Semester-Team-Taskboard.git
cd Semester-Team-Taskboard
pip install -r requirements.txt
python server.py
```

Open http://localhost:8000.

## REST API

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /api/tasks | List and filter tasks |
| GET | /api/tasks/1 | Read a task |
| POST | /api/tasks | Create a task |
| PUT | /api/tasks/1 | Update a task |
| DELETE | /api/tasks/1 | Delete a task |
| GET | /api/summary | Task statistics |
| GET | /health | Health check |

## Testing

```bash
python -m unittest -v
```

Manual integration testing covers task creation, editing, deletion, filtering, status updates and persistence.

## Deployment

The application is hosted on Render with Neon PostgreSQL for persistent storage. Database credentials are configured through the DATABASE_URL environment variable.

This is an unauthenticated academic demonstration intended for sample data only.

## Team Collaboration

Development was coordinated through individual Git commits, branches and a pull request.

Frontend pull request: https://github.com/SatishThePro/Semester-Team-Taskboard/pull/1

## Screenshots

![Local Dashboard](screenshots/01_Team_Taskboard_Dashboard.png)

![Deployed Dashboard](screenshots/02_Dashboard.png)

