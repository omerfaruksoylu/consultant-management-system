# Consultant Management System

**Constraint-aware scheduling for departments working with consulting firms**

Graduation project, Software Engineering, Altınbaş University (2026–2027) · Ömer Faruk Soylu

## Project Overview

A web application in which a planner assigns tasks to external consultants and the system automatically rejects any assignment that breaks one of the consultant's restrictions, showing the reason. Admins, planners and consultants each see only the pages of their role, and each department sees only its own data.

## Problem

Many departments (IT, accounting, human resources and others) work with consultants from consulting firms. Each consultant has restrictions: the weekdays they work, leave days, a maximum number of days per week and a monthly budget in days. Planning is usually done in meetings and with manually prepared schedules, so the planner has to remember all of these restrictions. This leads to mistakes and misunderstandings between the company and the consulting firm.

## Objectives

- Check the four restriction types automatically when a task is assigned, and explain every rejection.
- Give each role only the functions it needs: the admin manages departments, the planner manages consultants and tasks, the consultant sees his or her own tasks.
- Keep the data of different departments separate and store passwords securely.

## Main Features

- Login with three roles: admin, planner and consultant (passwords stored as salted PBKDF2-SHA256 hashes)
- Departments: the admin adds departments, switches between them and creates planner accounts; a planner sees and changes only his or her department's data
- Consultants with working weekdays, a weekly day limit and a monthly budget; leave days (add and delete)
- Task assignment with an automatic check of the four restriction types; a rejected task is not saved and the reason is shown
- Capacity table: used days of each consultant in the week and the month, shown in red when a limit is reached
- Calendars: consultants see their own tasks, planners see the tasks and leave days of their department
- Deleting a task or a leave day frees the day for a new assignment
- Every user can change his or her own password
- 26 automated tests (unit, system over HTTP and performance)

## Architecture

![Architecture](docs/design/architecture.png)

The browser sends HTML forms to the FastAPI application over HTTP. FastAPI checks the login (signed session cookie), the user's role and department, and then calls the restriction check module (`constraints.py`), which contains only the rules and no web or database code. Data is read and saved in SQLite through SQLAlchemy, and Jinja2 builds the HTML page that is returned to the browser.

## Technology Stack

| Technology | Used for | Why |
|---|---|---|
| Python 3.14 | Whole project | One language for rules, web and tests |
| FastAPI + Uvicorn | Web application and server | Simple request handling, form validation, built-in test client |
| Jinja2 | Server-rendered HTML pages | No separate frontend project for a one-person, nine-week project (React was considered and not chosen) |
| Pico CSS 2.1.1 | Page design | One CSS file stored in the project, so the pages also work without internet |
| SQLAlchemy + SQLite | Database | No database server to install; one file is enough for one department |
| itsdangerous, python-dotenv | Signed login cookie; settings from `.env` | Secrets stay out of the code and out of Git |
| pytest + httpx2 | Automated tests | Unit, system and performance tests in one tool |
| Poetry | Dependencies | Exact versions in `poetry.lock`; test tools in a separate group |

## Installation

### Prerequisites

| Tool | Version tested | Check with |
|---|---|---|
| Python | 3.14.7 (3.13 or newer is required) | `python --version` |
| Poetry | 2.5.1 | `poetry --version` |
| Git | any recent version | `git --version` |

Poetry is installed once per computer; see https://python-poetry.org/docs/#installation. All other dependencies are listed in `backend/pyproject.toml`, and their exact versions are fixed in `backend/poetry.lock`.

### Download and install

```
git clone https://github.com/omerfaruksoylu/consultant-management-system.git
cd consultant-management-system/backend
poetry install
```

`poetry install` creates a virtual environment in `backend/.venv` (set in `poetry.toml`) and installs the exact versions from `poetry.lock`, including the test tools (pytest, httpx2). To install only what the application needs, without the test tools, use `poetry install --without dev`.

## Configuration


Copy the example settings file and edit the copy:

```
copy .env.example .env          (Windows)
cp .env.example .env            (macOS / Linux)
```

Open `backend/.env` in an editor and replace both `change-me` values:

| Setting | Meaning |
|---|---|
| `CMS_SECRET_KEY` | Long random text that signs the login cookie, for example the output of `poetry run python -c "import secrets; print(secrets.token_hex(32))"` |
| `CMS_DEMO_PASSWORD` | Password of all demo users |

The `.env` file is ignored by Git and must never be uploaded.

## Running the Project

From the `backend` folder:

```
poetry run python -m uvicorn app.main:app --reload
```

Expected output (the first time):

```
Demo users created: admin, planner_it, planner_hr, ayse (password: CMS_DEMO_PASSWORD in .env)
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Application startup complete.
```

Open http://127.0.0.1:8000 in a browser and log in. On the first start, the database file `backend/cms.db` is created with invented demo data: departments IT and HR, two consultants and four users. All demo users use the password `CMS_DEMO_PASSWORD` from `.env`.

See [Usage](#usage) for the demo users and an example workflow.

## Running Tests

From the `backend` folder:

```
poetry run python -m pytest -v
```

Expected result: `26 passed`. The tests use their own database file (`cms_test.db`) and their own settings, so they do not change `cms.db` and do not need `.env`. To see the measured time of the performance test (NFR-03):

```
poetry run python -m pytest -s tests/test_performance.py
```

## Troubleshooting

| Problem | Cause and solution |
|---|---|
| `RuntimeError: Missing settings: copy .env.example to .env and fill in the values.` | The `.env` file is missing or a value is empty. See [Configuration](#configuration). |
| `...\.venv\Scripts\pytest.exe' was blocked by your organization's Device Guard policy` (Windows) | Windows application control blocks the small `.exe` launchers that are created in `.venv\Scripts` during installation. This happened during the clean-installation test. Run the tools through Python, as in the commands above: `poetry run python -m pytest` and `poetry run python -m uvicorn ...`, not `poetry run pytest`. |
| `poetry` is not recognized | Poetry is not installed or not on the PATH. Install it as described in the Poetry documentation, then open a new terminal. |
| `ImportError: DLL load failed while importing _util_cy` (Windows) | Windows Smart App Control blocked SQLAlchemy's compiled files. This happened with SQLAlchemy 2.1.8 during development, but not with 2.1.9. Delete the compiled files; SQLAlchemy then uses its pure Python versions: `Get-ChildItem .venv\Lib\site-packages\sqlalchemy -Recurse -Filter *.pyd \| Remove-Item` |
| `no such column` error after updating the code | The database was created by an older version of the code. Stop the server and delete `cms.db`; it is created again with the demo data. |
| Port 8000 is already in use | Another server is still running. Stop it with Ctrl+C, or start on another port: `poetry run python -m uvicorn app.main:app --port 8001` |

## Usage

All demo users use the password `CMS_DEMO_PASSWORD` from `.env`. The demo data is invented.

| Username | Role | Can do |
|---|---|---|
| `admin` | Admin | Add departments, view each department, add planners |
| `planner_it` | Planner, IT | Add consultants and leave days, assign tasks, see capacity and the calendar (IT only) |
| `planner_hr` | Planner, HR | The same for the HR department |
| `ayse` | Consultant | See her own tasks on a calendar (read-only) |

Every user can change the password under **Password** in the menu.

Example: log in as `planner_it`, select Ayse Demo, enter 2026-11-18 and a title, and click Assign. The page shows "Rejected: Consultant is on leave on 2026-11-18." Enter 2026-11-16 instead: the task is saved and appears in the table.

A task or a leave day can be removed with its Delete button; the day can then be assigned again. **Calendar** shows the whole department; use Previous and Next to change the month. To start again with fresh demo data, stop the server and delete `cms.db`.

## Screenshots

| Planner page with capacity | Rejected assignment |
|---|---|
| ![Planner page](docs/weekly-progress/week-09/01-planner-capacity.png) | ![Rejected assignment](docs/weekly-progress/week-09/05-rejected-friday.png) |

| Department calendar (planner) | Consultant calendar |
|---|---|
| ![Department calendar](docs/weekly-progress/week-09/02-planner-calendar.png) | ![Consultant calendar](docs/weekly-progress/week-09/03-consultant-calendar.png) |

| Admin: one department |
|---|
| ![Admin department view](docs/weekly-progress/week-09/04-admin-department-view.png) |

## Repository Structure

```
consultant-management-system/
├── README.md
├── .gitignore
├── backend/
│   ├── pyproject.toml            # Dependencies (Poetry); test tools in the "dev" group
│   ├── poetry.lock               # Exact versions of all packages
│   ├── poetry.toml               # Virtual environment in backend/.venv
│   ├── pytest.ini                # Test settings
│   ├── .env.example              # Required settings (copy to .env)
│   ├── app/
│   │   ├── main.py               # Pages, forms, login, role and department checks
│   │   ├── constraints.py        # Restriction check (four restriction types)
│   │   ├── database.py           # SQLite connection and tables
│   │   ├── security.py           # Password hashing
│   │   ├── templates/            # Jinja2 pages (base.html = common layout)
│   │   └── static/               # Pico CSS file
│   └── tests/
│       ├── conftest.py           # Test settings and a fresh test database for every test
│       ├── test_constraints.py   # Unit tests: restriction check
│       ├── test_web.py           # System tests over HTTP
│       └── test_performance.py   # Performance test (NFR-03)
└── docs/
    ├── report-draft.md           # Graduation Project Report
    ├── project-description.md    # Week 1 project description
    ├── references.md             # Week 1 references
    ├── design/                   # Architecture diagram (PNG and draw.io source)
    └── weekly-progress/          # Weekly logs (week03–week09) and screenshots
```

## Known Limitations

- Consultant accounts cannot be created in the application; only the demo consultant can log in.
- Tasks and consultants cannot be edited; a wrong task is deleted and assigned again.
- The department calendar cannot be filtered by consultant name.
- Runs on one computer with SQLite; not deployed to a server.

## Future Improvements

1. Consultant accounts created by the planner
2. Editing tasks and consultants; a name filter in the calendar; a "completed" status for tasks
3. Planning directly from the calendar
4. Deployment with PostgreSQL and Docker
5. An AI assistant that manages restrictions and tasks by chat, using the same restriction check

## Author

Ömer Faruk Soylu — design, implementation, testing and documentation.
Supervisor: Dr. F. Kuzey Edes Huyal.

## References

- Graduation Project Report: [docs/report-draft.md](docs/report-draft.md)
- FastAPI documentation: https://fastapi.tiangolo.com/
- SQLAlchemy documentation: https://docs.sqlalchemy.org/
- pytest documentation: https://docs.pytest.org/
- Poetry documentation: https://python-poetry.org/docs/
- Van den Bergh, J. et al. (2013). Personnel scheduling: A literature review. *European Journal of Operational Research, 226*(3), 367–385. https://doi.org/10.1016/j.ejor.2012.11.029