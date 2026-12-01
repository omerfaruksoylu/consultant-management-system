# Consultant Management System

Constraint-Aware Scheduling for Departments Working with Consulting Firms

## Project Description

Many companies work with consulting firms. Working with a consulting firm is often cheaper, and the company does not have to manage salary payments or insurance for each person. Companies can also choose the best firm and end the collaboration whenever they want. However, planning between companies and consultants is still done through meetings and manually prepared schedules. The problem is that there are many restrictions. For example, one consultant does not work on Mondays and Thursdays, and the same consultant is not available on Friday of the following week. The person who prepares the schedule has to keep all of this information in mind. My goal is to add these restrictions to a system and make this planning much easier. In this way, mistakes will be reduced, and the process will be quicker and easier.

## Objective

I want to develop an internal web application. The person who prepares the schedule will manage all of these restrictions in one place. People from the consulting firm will be able to see their tasks on a calendar and follow their work easily.

## Target Users

- **Admin:** manages the system and creates departments
- **Planner:** manages consultants, restrictions and task assignments in one department
- **Consultant:** views their own tasks on a read-only calendar

## Planned Features

- Login with three roles: admin, planner and consultant
- Department management
- Consultant management with four restriction types:
  - working weekdays
  - leave days
  - weekly day limit
  - monthly budget limit (in days)
- Task assignment with an automatic restriction check
- Read-only task view for consultants

## Scope

**Included in the first version:** login and roles, departments, consultants and restrictions, task assignment with restriction check, consultant calendar.

**Not included in the first version:** automatic e-mail invitations, AI agent, mobile application, Excel import.

## Planned Technologies

- **Backend:** Python, FastAPI, SQLAlchemy
- **Database:** SQLite
- **Frontend:** Server-rendered HTML pages with Jinja2 templates
- **Testing:** pytest
- **Deployment:** Docker (if time allows)

## Requirements

Functional and non-functional requirements are listed in the Graduation Project Report: [docs/report-draft.md](docs/report-draft.md) (sections 7 and 8).

## Architecture

The user works in a web browser. The browser sends requests to a FastAPI application on the server. FastAPI checks the login and department, runs the restriction check, reads and writes data in a SQLite database, and returns HTML pages created with Jinja2 templates.

![System architecture](docs/design/architecture.png)

Details: Graduation Project Report, section 12.

## Installation and Running

### Prerequisites

| Tool | Version tested | Check with |
|---|---|---|
| Python | 3.14.7 (3.13 or newer is required) | `python --version` |
| Poetry | 2.5.1 | `poetry --version` |
| Git | any recent version | `git --version` |

Poetry is installed once per computer; see https://python-poetry.org/docs/#installation. All other dependencies are listed in `backend/pyproject.toml`, and their exact versions are fixed in `backend/poetry.lock`.

### 1. Download and install

```
git clone https://github.com/omerfaruksoylu/consultant-management-system.git
cd consultant-management-system/backend
poetry install
```

`poetry install` creates a virtual environment in `backend/.venv` (set in `poetry.toml`) and installs the exact versions from `poetry.lock`, including the test tools (pytest, httpx2). To install only what the application needs, without the test tools, use `poetry install --without dev`.

### 2. Configure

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

### 3. Run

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

| Username | Role | Can do |
|---|---|---|
| `admin` | Admin | Add departments |
| `planner_it` | Planner, IT | Add consultants and leave days, assign tasks (IT only) |
| `planner_hr` | Planner, HR | The same for the HR department |
| `ayse` | Consultant | See her own tasks (read-only) |

Example: log in as `planner_it`, select Ayse Demo, enter 2026-11-18 and a title, and click Assign. The page shows "Rejected: Consultant is on leave on 2026-11-18." Enter 2026-11-16 instead: the task is saved and appears in the table.

To start again with fresh demo data, stop the server and delete `cms.db`.

### 4. Run the tests

```
poetry run python -m pytest -v
```

Expected result: `13 passed`. The tests use their own database file (`cms_test.db`) and their own settings, so they do not change `cms.db` and do not need `.env`. To see the measured time of the performance test (NFR-03):

```
poetry run python -m pytest -s tests/test_performance.py
```

### Common installation problems

| Problem | Cause and solution |
|---|---|
| `RuntimeError: Missing settings: copy .env.example to .env and fill in the values.` | The `.env` file is missing or a value is empty. Do step 2. |
| `...\.venv\Scripts\pytest.exe' was blocked by your organization's Device Guard policy` (Windows) | Windows application control blocks the small `.exe` launchers that are created in `.venv\Scripts` during installation. This happened during the clean-installation test. Run the tools through Python, as in the commands above: `poetry run python -m pytest` and `poetry run python -m uvicorn ...`, not `poetry run pytest`. |
| `poetry` is not recognized | Poetry is not installed or not on the PATH. Install it as described in the Poetry documentation, then open a new terminal. |
| `ImportError: DLL load failed while importing _util_cy` (Windows) | Windows Smart App Control blocked SQLAlchemy's compiled files. This happened with SQLAlchemy 2.1.8 during development, but not with 2.1.9. Delete the compiled files; SQLAlchemy then uses its pure Python versions: `Get-ChildItem .venv\Lib\site-packages\sqlalchemy -Recurse -Filter *.pyd \| Remove-Item` |
| `no such column` error after updating the code | The database was created by an older version of the code. Stop the server and delete `cms.db`; it is created again with the demo data. |
| Port 8000 is already in use | Another server is still running. Stop it with Ctrl+C, or start on another port: `poetry run python -m uvicorn app.main:app --port 8001` |

## Repository Structure

```
consultant-management-system/
├── README.md                     # Project overview (this file)
├── .gitignore
├── backend/
│   ├── pyproject.toml            # Dependencies (Poetry); test tools in the "dev" group
│   ├── poetry.lock               # Exact versions of all packages
│   ├── poetry.toml               # Poetry setting: virtual environment in backend/.venv
│   ├── pytest.ini                # Test settings
│   ├── .env.example              # Required settings (copy to .env)
│   ├── app/
│   │   ├── main.py               # Pages, form handling, login, role and department checks
│   │   ├── constraints.py        # Restriction check (four restriction types)
│   │   ├── database.py           # SQLite connection and tables
│   │   ├── security.py           # Password hashing
│   │   └── templates/            # Jinja2 pages (base.html = common layout)
│   └── tests/
│       ├── conftest.py           # Test settings and a fresh test database for every test
│       ├── test_constraints.py   # Unit tests: restriction check
│       ├── test_web.py           # System tests over HTTP: login, roles, departments, tasks
│       └── test_performance.py   # Performance test (NFR-03)
└── docs/
    ├── report-draft.md           # Graduation Project Report (updated every week)
    ├── project-description.md    # Week 1: project description
    ├── references.md             # Week 1: academic and technical references
    ├── design/
    │   ├── architecture.png      # Week 3: system architecture diagram
    │   └── architecture.drawio   # Week 3: editable diagram source (draw.io)
    └── weekly-progress/
        ├── week03.md             # Week 3: progress log
        ├── week04.md             # Week 4: progress log
        ├── week05.md             # Week 5: progress log
        ├── week06.md             # Week 6: testing report sheet
        ├── week07.md             # Week 7: progress log and reproducibility test
        ├── week-04/              # Week 4: screenshots
        ├── week-05/              # Week 5: screenshots
        └── week-07/              # Week 7: clean-installation screenshots
```

## Current Status

Week 7 - Reproducibility, installation and integration.

**Working now:**
- Login with three roles: admin, planner, consultant (passwords stored as salted hashes)
- Departments: the admin adds departments; each planner sees and changes only his or her department's data
- Adding consultants (working days, weekly limit, monthly budget) and leave days
- Task assignment with an automatic check of the four restriction types; a rejected task is not saved and the reason is shown
- Consultants see their own tasks (read-only)
- 13 automated tests (unit, system over HTTP, performance); all pass

**Known limitations:**
- All demo users share one password; there is no page to create users or change passwords
- Tables show consultant ids and working-day numbers instead of names
- The consultant's tasks are shown as a list, not as a calendar
- Adding departments and password storage have no separate automated tests

### Week 1 - Project definition and research
- [x] Project idea, problem and objective defined
- [x] Initial README created
- [x] Academic and technical references reviewed
- [x] Initial report sections drafted

### Week 2 - Requirements analysis and planning
- [x] Functional and non-functional requirements
- [x] Scope, constraints, assumptions and user stories
- [x] Development plan and GitHub Issues

### Week 3 - Architecture and technical design
- [x] Architecture diagram, components and system boundaries
- [x] End-to-end data flow and database design
- [x] Technology decisions (SQLite, server-rendered templates)
- [x] Report updated with system design and references

### Week 4 - First working prototype
- [x] Development environment and project structure
- [x] SQLite database with consultants, leave days and tasks
- [x] Task assignment page with restriction check (FR-05)
- [x] Normal, boundary and invalid inputs verified; one defect found and fixed
- [x] Report chapter 13 (Implementation, Stage 1)

### Week 5 - Core implementation
- [x] Stage 2: forms to add consultants and leave days (FR-03, FR-04)
- [x] Stage 3: login with roles, departments, consultant view (FR-01, FR-02, FR-06, NFR-01, NFR-02)
- [x] Settings and secrets moved to `.env`; common page layout (`base.html`)
- [x] Report chapter 14 (Implementation, Architecture, Technology Stack, Stages 2 and 3)

### Week 6 - Testing and validation
- [x] Testing strategy: unit, system (HTTP) and performance tests, separate test database
- [x] One defect found (duplicate leave day), corrected and retested
- [x] Report chapter 15 (Testing Methodology, Results, Validation, Stage 4)

### Week 7 - Reproducibility, installation and integration
- [x] Dependencies managed with Poetry (`pyproject.toml`, `poetry.lock`)
- [x] Installation guide with common problems
- [x] Clean-installation test from a fresh clone; two problems found, corrected and retested
- [x] Report chapter 16 (Installation, Reproducibility test, Stage 5)

### Next
- [ ] Week 8 - Report completion and final README
