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

## How to Run

Requirements: Python (developed with 3.14.7) and Git.

```
git clone https://github.com/omerfaruksoylu/consultant-management-system.git
cd consultant-management-system/backend
python -m venv venv
venv\Scripts\python.exe -m pip install -r requirements.txt
copy .env.example .env
```

Open `backend/.env` in an editor and set both values: `CMS_SECRET_KEY` (a long random text, for example the output of `python -c "import secrets; print(secrets.token_hex(32))"`) and `CMS_DEMO_PASSWORD`. The `.env` file is not uploaded to GitHub. Then start the server:

```
venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000 in a browser. On the first start, the database file `backend/cms.db` is created with invented demo data: departments IT and HR, two consultants, and four users. All demo users use the password `CMS_DEMO_PASSWORD` from `.env`.

| Username | Role | Can do |
|---|---|---|
| `admin` | Admin | Add departments |
| `planner_it` | Planner, IT | Add consultants and leave days, assign tasks (IT only) |
| `planner_hr` | Planner, HR | The same for the HR department |
| `ayse` | Consultant | See her own tasks (read-only) |

To start again with fresh demo data, stop the server and delete `cms.db`.

Run the tests (from the `backend` folder):

```
venv\Scripts\python.exe -m pytest -v
```

Expected result: `13 passed`. The tests use their own database file (`cms_test.db`) and their own settings, so they do not change `cms.db` and do not need `.env`. To see the measured time of the performance test (NFR-03):

```
venv\Scripts\python.exe -m pytest -s tests/test_performance.py
```

The commands above are for Windows. On macOS or Linux, use `venv/bin/python` instead of `venv\Scripts\python.exe`.

**Note for Windows with Smart App Control:** if the start fails with `ImportError: DLL load failed while importing _util_cy`, Windows is blocking the compiled SQLAlchemy files. Delete them; SQLAlchemy then uses its pure Python versions:

```
Get-ChildItem venv\Lib\site-packages\sqlalchemy -Recurse -Filter *.pyd | Remove-Item
```

## Repository Structure

```
consultant-management-system/
├── README.md                     # Project overview (this file)
├── .gitignore
├── backend/
│   ├── requirements.txt          # Exact package versions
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
        ├── week-04/              # Week 4: screenshots
        └── week-05/              # Week 5: screenshots
```

## Current Status

Week 6 - Testing and validation.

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

### Next
- [ ] Week 7 - Reproducibility, installation and integration
