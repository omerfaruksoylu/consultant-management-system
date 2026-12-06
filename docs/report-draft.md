# Consultant Management System

Graduation Project Report

Student: Ömer Faruk Soylu
Repository: https://github.com/omerfaruksoylu/consultant-management-system

## Abstract

Departments that work with consulting firms usually plan the consultants' work in meetings and manually prepared schedules, and the planner has to remember each consultant's working days, leave days, weekly day limit and monthly budget. This project developed the Consultant Management System, a web application in which these four restrictions are checked automatically when a task is assigned. The system was built with FastAPI, server-rendered Jinja2 pages, SQLAlchemy and SQLite. It supports three roles (admin, planner and consultant), separates the data of departments, and stores passwords as salted hashes. Planners see each consultant's used capacity and a calendar of their department, and consultants see their own tasks on a calendar. 26 automated tests (unit, system and performance tests) pass, the pages of a department with 51 consultants load in well under one second, and the project was installed from a fresh clone by following the README. The main limitation is that consultant login accounts cannot yet be created in the application.

## 1. Introduction

Many companies work with consulting firms. Working with a consulting firm is often cheaper, and the company does not have to manage salary payments or insurance for each person. Companies can also choose the best firm and end the collaboration whenever they want.

## 2. Problem Statement

Planning between companies and consultants is still done through meetings and manually prepared schedules. The problem is that there are many restrictions. For example, one consultant does not work on Mondays and Thursdays, and the same consultant is not available on Friday of the following week. The person who prepares the schedule has to keep all of this information in mind. Research on spreadsheets also shows that mistakes in manually prepared spreadsheets are common and very hard to notice (Panko, 2015).

## 3. Motivation

My goal is to add these restrictions to a system and make this planning much easier. In this way, mistakes will be reduced, and the process will be quicker and easier. Personnel scheduling is a well-studied problem, and the restrictions used in this project belong to known constraint groups in the literature, namely time-related constraints and cost measures (Van den Bergh et al., 2013).

## 4. Project Objective

I want to develop an internal web application. The person who prepares the schedule will manage all of these restrictions in one place. People from the consulting firm will be able to see their tasks on a calendar and follow their work easily.

The system will have three types of users:

- The admin who manages the system
- The person who prepares the schedule
- Consultant firm workers

## 5. Preliminary Scope

### 5.1 Included in the first version

- Managing the restrictions of consultants
- A calendar where consultants can see their tasks

### 5.2 Not included in the first version

- In the future, the system may also send calendar invitations automatically.
- AI agents are becoming very popular. In the future, I want to add an AI agent that can manage restrictions easily. For example, restrictions could be managed through voice chat, and the agent would update the calendar automatically.

## 6. Requirements Analysis

### 6.1 Review of the Week 1 Definition

**Who is the primary user or stakeholder?**
The primary users are the people in the company who plan the work, and the consultants from the consulting firms who do the work. The system is not limited to one field: any department that works with a consulting firm, such as IT, accounting or human resources (for example for payroll), can use it. Other stakeholders are the consulting firms themselves and the company management, because they are affected by how the consultants' time and budget are used.

**What specific problem does this user have?**
As described in the problem statement, planning is done through meetings and manually prepared schedules. The planner has to remember many restrictions for each consultant, and this causes mistakes and misunderstandings.

**What is the single most important result?**
To make the planning process easier by turning it into an automated system. The planner can plan much more easily because the system checks the restrictions, and each consultant can see their own work clearly.

**Which features are essential for the first prototype?**
The tasks that are assigned must be shown correctly in a table. Small bugs are acceptable at this stage, but the main structure must work so that it can be shown to a user. Login and the calendar view can wait.

**Checkpoint**
The system is used by planners in companies that work with consulting firms, and by the consultants of these firms. Today, planning is done through meetings and manually prepared schedules, so the planner has to keep many restrictions in mind, such as working days, leave days, a weekly day limit and a monthly budget limit. This leads to mistakes and misunderstandings between the company and the consulting firm. The first version will let the planner assign tasks while the system checks these restrictions automatically, and it will show the assigned tasks in a table. Compared to Week 1, two things changed: a third user role (the planner) was added, and the restrictions were defined more clearly as four types.

### 6.2 User Roles

Table 1 shows the three user roles of the system and what each role can do.

*Table 1: User roles*

| Role | Description |
|---|---|
| Admin | Manages the system and creates departments and planner accounts. |
| Planner | Manages consultants, restrictions and task assignments in one department. |
| Consultant | Views only their own tasks on a read-only calendar. |

## 7. Functional Requirements

Table 2 lists the functional requirements; their final status is shown in Table 17 (section 17.1). Each requirement has a priority: Must (required for the first version), Should (important but can come later) or Could (only if time allows).

*Table 2: Functional requirements*

| ID | Requirement statement | Priority |
|---|---|---|
| FR-01 | The system shall allow a user to log in with a username and password and shall show only the pages allowed for the user's role (admin, planner or consultant). | Must |
| FR-02 | The system shall allow the admin to create a department. | Must |
| FR-03 | The system shall allow the planner to add a consultant with working weekdays, a weekly day limit and a monthly budget limit (in days). | Must |
| FR-04 | The system shall allow the planner to add leave days for a consultant. | Must |
| FR-05 | The system shall reject a task assignment that falls on a non-working day or a leave day, or exceeds the weekly limit or the monthly budget, and shall display the reason. | Must |
| FR-06 | The system shall display a consultant's assigned tasks on a read-only calendar for that consultant. | Should |

## 8. Non-Functional Requirements

Table 3 lists the non-functional requirements and how each one will be verified.

*Table 3: Non-functional requirements*

| ID | Quality | Requirement | How to verify |
|---|---|---|---|
| NFR-01 | Security | User passwords shall be stored only as salted hashes, never as plain text. | Inspect the database after creating a user; an automated test checks that the stored value is different from the password. |
| NFR-02 | Security / data isolation | A planner shall not be able to view or change data that belongs to another department. | An automated test logs in as a planner of department A and checks that requests for department B data are rejected. |
| NFR-03 | Performance | The calendar of one department with 50 consultants for one month shall load within 2 seconds on the development laptop. | Measure the API response time with test data of 50 consultants. |

## 9. Scope, Constraints and Assumptions

Table 4 summarises what is included and excluded, the main project constraints and the assumptions.

*Table 4: Scope, constraints and assumptions*

| Category | Item |
|---|---|
| In scope | Login with three roles (admin, planner, consultant) |
| In scope | Managing departments, consultants and their four restriction types |
| In scope | Task assignment with automatic restriction check |
| In scope | Read-only calendar for consultants |
| Out of scope | Automatic e-mail or calendar invitations |
| Out of scope | AI agent for managing restrictions by voice or chat |
| Out of scope | Mobile application and Excel import |
| Constraint | The project must be completed in nine weeks by one developer. |
| Constraint | The developer is also attending another intensive training programme during the semester. |
| Constraint | Development and testing are done on one personal laptop. |
| Assumption | Users have a modern web browser and access to the company network. |
| Assumption | Each consultant belongs to only one department. |

The most important limitation is time. For this reason, the first version focuses on the restriction check, which is the core value of the system. Docker-based installation and live deployment will be added only if time allows.

## 10. User Stories

**US-01 — Blocking an invalid assignment** (FR-05)
As a planner, I want the system to stop me when I assign a task to a consultant on a day they cannot work, so that I do not create a wrong schedule.

Acceptance criteria:
1. Given a consultant who is on leave on 14 October, when the planner assigns a task on that day, the task is not saved.
2. The system displays the reason, for example "Consultant is on leave on 2026-10-14".

**US-02 — Respecting the monthly budget** (FR-03, FR-05)
As a planner, I want the system to count the days already assigned in a month, so that the budget agreed with the consulting firm is not exceeded.

Acceptance criteria:
1. Given a consultant with a monthly budget of 8 days and 8 assigned days in October, when the planner assigns a 9th day in October, the task is not saved and the reason is displayed.
2. When the planner assigns a task in November for the same consultant, the assignment is accepted.

**US-03 — Viewing my own tasks** (FR-01, FR-06)
As a consultant, I want to see my tasks on a calendar, so that I know where and when I work without asking the planner.

Acceptance criteria:
1. When a consultant logs in, the calendar shows only the tasks assigned to that consultant.
2. The consultant cannot create, change or delete any task.

## 11. Development Plan

Table 5 shows the planned milestone for each remaining week.

*Table 5: Development plan*

| Week | Project-specific milestone |
|---|---|
| Week 3 | Architecture diagram, database tables (departments, users, consultants, leave days, tasks) and API endpoint list |
| Week 4 | Prototype: the planner can add a consultant and assign tasks, invalid assignments are rejected with a reason, and the assigned tasks are shown in a table |
| Week 5 | Login with three roles, department data isolation and the first web pages (consultant list, task assignment) |
| Week 6 | Read-only consultant calendar and automated tests for all four restrictions and for data isolation |
| Week 7 | Installation guide with requirements files; Docker setup and live demo if time allows |
| Week 8 | Report completion, professional README and screenshots |
| Week 9 | Final demonstration and presentation |

## 12. Methodology and System Design

### 12.1 Methodology

The project follows an incremental approach. The most important part of the system, the restriction check, is developed and tested first as a separate module. After that, the web layer, the database and the login are added around it step by step. Each week ends with a small result that can be demonstrated, as shown in the development plan (Table 5). This approach fits the project because the main risk is in the restriction logic, not in the user interface, so the core is verified before the rest is built.

### 12.2 Proposed System

The goal of the system is to let a planner assign tasks to consultants while the system checks the restrictions automatically. The users are the admin, the planner and the consultant (Table 1). The main functions are department and consultant management, task assignment with a restriction check, and a read-only view of tasks for consultants.

The system has clear boundaries. Users only use a web browser on their own computer. The web application and the database run together on one server inside the company network. The system does not depend on any external service or API, and it does not send e-mails.

### 12.3 System Architecture

Figure 1 presents the proposed architecture.

![Figure 1](design/architecture.png)

*Figure 1: System architecture of the Consultant Management System*

The user opens a page in the web browser and sends a form, for example a new task assignment. The browser sends this request over HTTP to the FastAPI application on the server. FastAPI first checks who the user is and which department they belong to. If the request is a task assignment, FastAPI reads the consultant's restrictions and existing tasks from the SQLite database and passes them to the restriction check module. If the assignment is allowed, the task is saved in the database; if not, it is rejected with a reason. In both cases, FastAPI creates the result page with a Jinja2 template and sends it back to the browser as HTML. If the database cannot be reached, nothing is saved and the user sees an error message. This structure was selected because all processing happens in one place on the server, which keeps the system simple for a single developer.

Table 6 describes the responsibility of each component.

*Table 6: Component responsibilities*

| Component | Responsibility / main input | Output / connection |
|---|---|---|
| Web browser (user's computer) | Shows pages and sends forms entered by the user | HTTP requests to FastAPI |
| FastAPI application (server) | Receives requests, checks login and department, calls the restriction check, creates HTML pages with Jinja2 templates | HTML pages to the browser; read and write operations to the database |
| Restriction check module (inside FastAPI) | Receives a consultant, the existing tasks and a date; checks the four restriction types | "Allowed" or "rejected" with a reason |
| SQLite database (server) | Stores departments, users, consultants, leave days and tasks | Data to FastAPI through SQLAlchemy |

### 12.4 Example Data Flow: Assigning a Task

Table 7 follows one important use case, a planner assigning a task, from beginning to end.

*Table 7: End-to-end flow of a task assignment*

| Step | Component | Input, operation and output |
|---|---|---|
| 1 | Web browser | The planner selects a consultant, enters a task title and a date, and sends the form. |
| 2 | FastAPI application | Checks that the user is logged in as a planner and that the consultant belongs to the planner's department. Checks that the date is valid. |
| 3 | SQLite database | Returns the consultant's working days, weekly limit, monthly budget, leave days and existing tasks. |
| 4 | Restriction check module | Checks the four restriction types. If one fails, it returns the reason, for example "Consultant is on leave on 2026-10-14". |
| 5 | FastAPI application | If allowed, saves the task and shows the updated task table. If rejected, does not save anything and shows the reason on the page. |

Failure case: if the database is not available in step 3, the task is not saved and the planner sees an error message asking them to try again.

### 12.5 Data Design

The data entered into the system are departments, users, consultants with their restrictions, leave days and tasks. All data are stored in one SQLite database file on the server. Only demo data with invented names will be used during development. Passwords are stored as salted hashes (NFR-01). Table 8 shows the planned tables and their key fields.

*Table 8: Planned database tables*

| Table | Key fields |
|---|---|
| departments | id, name |
| users | id, username, password_hash, role (admin / planner / consultant), department_id, consultant_id (only for consultants) |
| consultants | id, name, department_id, working_weekdays, weekly_limit, monthly_budget_days |
| leave_days | id, consultant_id, date |
| tasks | id, consultant_id, title, date |

### 12.6 Requirements-to-Design Traceability

Table 9 shows how the most important requirements from Week 2 are handled in the design.

*Table 9: Requirements-to-design traceability*

| ID | Requirement in my project | Design response / component |
|---|---|---|
| FR-03 | Add a consultant with working weekdays, a weekly limit and a monthly budget | consultants table and a consultant form page in FastAPI |
| FR-05 | Reject an assignment that breaks a restriction and show the reason | Restriction check module, called by FastAPI before a task is saved |
| FR-06 | Show a consultant their own tasks (read-only) | A read-only monthly calendar that shows only tasks where the consultant id matches the logged-in user |
| NFR-01 | Passwords stored as salted hashes | Login part of FastAPI hashes passwords before saving them in the users table |
| NFR-02 | A planner cannot see another department's data | Every database query is filtered by the logged-in user's department in one central function |

### 12.7 Technology Selection

FastAPI was selected for the backend because it checks incoming data automatically using Python type hints and creates an interactive test page, which reduces the amount of code (FastAPI, n.d.-a). Table 10 records two important technology decisions.

*Table 10: Architecture decision records*

| | ADR-01 | ADR-02 |
|---|---|---|
| Issue | How should the user interface be built? | Which database should be used? |
| Selected option | Server-rendered pages with Jinja2 templates in FastAPI | SQLite |
| Alternative | React as a separate frontend application | PostgreSQL |
| Reason / trade-off | Everything stays in one language (Python) and one project, which fits a single developer with limited time. The trade-off is that pages are less interactive than in React (Meta Open Source, n.d.). | SQLite needs no installation or separate server and stores everything in one file. Its trade-off is weaker support for many users writing at the same time, which is acceptable for one department's planners (SQLite, n.d.). Because SQLAlchemy is used, a later move to PostgreSQL is possible. |
| Reference | FastAPI (n.d.-b) | SQLite (n.d.) |

### 12.8 Design Risks and Week 4 Prototype

Table 11 lists two realistic risks and how they will be handled early.

*Table 11: Design risks and mitigation*

| Risk | Potential impact | Mitigation / verification |
|---|---|---|
| R1: Week, month or date calculations in the restriction check are wrong | Invalid assignments could be accepted, which breaks the main goal | Automated tests for each restriction type, including edge cases such as a new week or a new month |
| R2: A planner can see data of another department | Private planning data could leak between departments | One central department filter for all queries and an automated test that tries to access another department's data |

**Week 4 prototype goal:** In Week 4, I will demonstrate a task assignment page, where the planner's form passes through FastAPI and the restriction check module to produce either a new row in the task table or a rejection message with the reason. A screenshot of both cases and the test output will prove that it works.

### 12.9 Changes Since Week 2

Two changes were made after the Week 2 requirements. First, the user interface will be built with server-rendered templates instead of React (ADR-01). Second, the calendar download as an .ics file (former FR-07, priority Could) was removed from the first version. Both changes were made to keep the project realistic for one developer within nine weeks. The Must requirements did not change.

In Week 9, after all requirements were met, I added a few features that make the system easier to use: a capacity table for planners, a department calendar, a department view for the admin, planner accounts created by the admin, password change for every user and the deletion of leave days. The pages were also given a cleaner design with Pico CSS.

## 13. Implementation

### 13.1 Overview and Technologies

The system was implemented between Week 4 and Week 9 in six development stages (section 16). It follows the architecture of Figure 1 without changes: the browser sends forms to a FastAPI application, which checks the login, role and department, runs the restriction check and stores the data in SQLite. Table 12 lists the final technologies and versions.

*Table 12: Technologies used (final versions)*

| Technology | Version | Purpose |
|---|---|---|
| Python | 3.14.7 | Programming language |
| FastAPI, Uvicorn | 0.163.2, 0.54.0 | Web application and server |
| Jinja2 | 3.1.6 | Server-rendered HTML pages |
| Pico CSS | 2.1.1 | Page design (one CSS file stored in the project) |
| SQLAlchemy, SQLite | 2.1.9 | Database access and database file |
| itsdangerous, python-dotenv | 2.2.0, 1.2.4 | Signed login cookie; settings from `.env` |
| pytest, httpx2 | 9.2.0, 2.17.0 | Automated tests |
| Poetry | 2.5.1 | Dependency management (`pyproject.toml`, `poetry.lock`) |

### 13.2 Main Modules

Table 13 shows the main source files and their responsibilities.

*Table 13: Source files*

| File | Responsibility |
|---|---|
| `app/constraints.py` | Restriction check: `check_assignment` tests the four restriction types and returns the first one that fails; `used_days` counts the assigned days in a week and a month and is used by both the check and the capacity table. It contains no web or database code, so it can be tested alone. |
| `app/database.py` | Database connection and the five tables of Table 8. |
| `app/security.py` | Password hashing with PBKDF2-SHA256 and a random salt per user (NFR-01). |
| `app/main.py` | Pages and forms: login and password change, role check (`get_user`), department check (`find_consultant`), departments and planner accounts, consultants, leave days, task assignment and deletion, capacity table and the two calendars (`month_view`). |
| `app/templates/`, `app/static/` | Jinja2 pages; `base.html` holds the common menu, style and message box; `_capacity.html` and `_calendar.html` are shared by several pages. `static/` holds the Pico CSS file. |
| `tests/` | Unit, system and performance tests (section 14). |

### 13.3 Main Workflow

1. **Input:** the planner selects a consultant, a date and a title and clicks "Assign".
2. **Processing:** FastAPI checks that the user is a planner and that the consultant belongs to the planner's department. `main.py` reads the consultant's working days, limits, leave days and existing tasks and calls `check_assignment`.
3. **Output:** if the assignment is allowed, it is saved and shown in the task table (Figure 2). Otherwise nothing is saved and the reason is shown (Figure 3).

The capacity table on the same page shows how many days each consultant has already used in the week and in the month of the last assignment. When a limit is reached, the value is shown in red, so the planner can see the restriction before trying another assignment.

![Figure 2](weekly-progress/week-09/01-planner-capacity.png)

*Figure 2: Planner page after an assignment. The weekly limit of the consultant is reached (2 / 2 days).*

![Figure 3](weekly-progress/week-09/05-rejected-friday.png)

*Figure 3: A rejected assignment: the consultant does not work on Fridays.*

A consultant sees his or her own tasks on a read-only monthly calendar (Figure 4). The planner adds consultants and leave days and sees the tasks and leave days of the whole department on a calendar (Figure 5). The admin adds departments, switches between them and creates planner accounts, so that a new department can be used (Figure 6). Every user can change his or her own password. A user who opens a page of another role is sent to his or her own home page.

![Figure 4](weekly-progress/week-09/03-consultant-calendar.png)

*Figure 4: The consultant's read-only calendar*

![Figure 5](weekly-progress/week-09/02-planner-calendar.png)

*Figure 5: Department calendar of the planner: tasks in blue, a leave day in orange*

![Figure 6](weekly-progress/week-09/04-admin-department-view.png)

*Figure 6: The admin's view of one department, with tabs to switch to another department*

### 13.4 Technical Challenges

- **Blocked library files.** In Week 4, Windows Smart App Control blocked the compiled `.pyd` files of SQLAlchemy 2.1.8, so the application did not start. I deleted these files; SQLAlchemy then used its pure Python versions. Turning off Smart App Control was rejected for security reasons. With SQLAlchemy 2.1.9 (Week 7) the problem did not occur again.
- **Empty task titles.** A title of only spaces passed the browser's `required` check and was saved. I added a server-side check with `title.strip()`.
- **Secrets in the code.** The first login version generated a random demo password and cookie key at every start. I moved both into a `.env` file, which is excluded from Git; `.env.example` lists the required settings.
- **Same rule in two places.** The capacity table had to show exactly the numbers that the restriction check uses. Instead of counting twice, I moved the counting into one function, `used_days`, which both parts call.
- **Errors on unexpected input.** A department name that already existed (also in other letter case) and an invalid month in the calendar address both caused a server error (HTTP 500). Both now show a message instead (T10, T14).

## 14. Testing and Validation

### 14.1 Method

I used three methods. **Unit tests** check the restriction rules alone. **System tests** use FastAPI's `TestClient` (FastAPI, n.d.-c) to send real HTTP requests, as a browser would, and check both the returned page and the database; this tests login, role and department checks, forms, rules and storage together. A **performance test** measures NFR-03 on the planner page and on the department calendar. All tests use pytest (pytest, n.d.) and a separate database file, `cms_test.db`, which is created again before every test, so the tests never change the development data.

### 14.2 Test Cases and Results

Table 14 lists all test cases. "Fail → Pass" means that the test first found an error, which was then corrected.

*Table 14: Test cases and results (Python 3.14.7)*

| ID | Objective | Input | Expected result | Status |
|---|---|---|---|---|
| U01–U05 | Restriction rules | Allowed day; non-working day; leave day; weekly limit; monthly budget | 1 allowed, 4 rejected with the reason | Pass |
| U06 | Capacity count | Tasks in the same week but another month, and of another consultant | Only the right days are counted | Pass |
| T01 | FR-01 login | Wrong password | Rejected; no access | Pass |
| T02 | FR-01 roles | Consultant opens the planner page and sends a task | Redirected; nothing saved | Pass |
| T03 | NFR-02 | HR planner assigns a task to an IT consultant | Rejected; nothing saved | Pass |
| T04 | FR-05 | Allowed day | Task saved | Pass |
| T05 | FR-05, US-01 | Leave day | Rejected; nothing saved | Pass |
| T06 | FR-04 | Same leave day twice | Second request rejected | Fail → Pass |
| T07 | FR-06, US-03 | Consultant opens the calendar | Only own tasks shown | Pass |
| T08 | FR-05 | Delete a task when the weekly limit is full | The day can be assigned again | Pass |
| T09 | NFR-02 | HR planner deletes an IT task | Rejected; nothing deleted | Pass |
| T10 | FR-06 | Next and previous month; invalid month in the address | Correct links; no error | Fail → Pass |
| T11 | FR-05 | Two tasks in one week | Capacity shows 1 / 2, then 2 / 2 in red | Pass |
| T12–T13 | NFR-01 | Change own password; wrong, short or mismatched input | New password works and is stored as a hash; invalid input rejected | Pass |
| T14 | FR-02 | Department name that already exists | Rejected with a message | Fail → Pass |
| T15–T17 | FR-02, NFR-02 | Admin switches departments; adds a planner; duplicate username | Only the chosen department shown; new planner can work; duplicate rejected | Pass |
| T18 | NFR-02 | Planner opens the department calendar | Only own department shown | Pass |
| T19 | FR-04, NFR-02 | Delete a leave day; other department tries the same | Day can be used again; other department rejected | Pass |
| P01 | NFR-03 | 51 consultants, 1,050 tasks | Planner page and calendar load in < 2 s | Pass (< 0.1 s) |

All 26 tests pass in the final version (`26 passed`). To check that the tests really detect errors, I removed important checks on purpose, one at a time: the department check (T03, T09 failed), the role check (T02), the shared capacity count (U06, T11), the password hashing (T12), the duplicate checks (T14, T17) and the department filter of the calendar (T18). Each time the related test failed.

### 14.3 Failure and Correction

In the first run, T06 failed (`1 failed, 12 passed`): the same leave day was saved twice, because `add_leave_day` did not check for an existing leave day. I added this check; after the retest all tests passed. The failing test and the correction are in separate commits (4c1c712, d334df0). In Week 9, T10 and T14 were written before the correction in the same way: both first failed with a server error and passed after the fix.

## 15. Installation and Reproducibility

### 15.1 Dependencies

In Week 7, the dependencies were moved from `requirements.txt` to Poetry (Python Poetry, n.d.). `pyproject.toml` lists the libraries, with the test tools in a separate development group, and `poetry.lock` fixes the exact versions. The README describes the installation step by step, including the configuration with `.env` and common problems.

### 15.2 Clean-Installation Test

I cloned the repository into a new folder and followed only the README. Table 15 shows the first run and the retest after the corrections.

*Table 15: Reproducibility test (Windows 11, 1 December 2026)*

| ID | Step | First run (98ad717) | Retest (364c07a) |
|---|---|---|---|
| R01 | Clone | Pass | Pass |
| R02 | `poetry install` | Pass | Pass |
| R03 | Copy `.env.example` to `.env` | Fail: file was named `env.example` | Pass |
| R04 | Start the server | Pass | Pass |
| R05 | Main use case | Pass | Pass (Figure 7) |
| R06 | Run the tests | Fail: `pytest.exe` blocked by Device Guard | Pass: 13 passed |

![Figure 7](weekly-progress/week-07/01-clean-install-rejected.png)

*Figure 7: Fresh installation: an assignment on a Thursday is rejected.*

Both problems were invisible on my development computer. The file was renamed (eb3a4da), and the README now runs all tools with `python -m` (for example `poetry run python -m pytest`), which uses the signed Python interpreter instead of the blocked launcher (364c07a).

## 16. Development Process

Table 16 summarises the six development stages.

*Table 16: Development stage records*

| Stage | Date | Objective and result | Problem and solution | Commits |
|---|---|---|---|---|
| 1 | 16 Nov 2026 | First prototype: task assignment with the restriction check (FR-05) | `.pyd` files blocked → deleted; empty titles accepted → server-side check | 1c9b5ac, a556657, a044845, 86b5699 |
| 2 | 16 Nov 2026 | Forms for consultants and leave days (FR-03, FR-04) | Browser check hid the server rule in testing → test repeated with all fields filled | a1b51e4 |
| 3 | 16–17 Nov 2026 | Login, roles, departments, consultant view (FR-01, FR-02, FR-06, NFR-01, NFR-02) | Random password and key → `.env`; old database without new columns → recreated | 0afa240 |
| 4 | 1 Dec 2026 | Automated tests | Duplicate leave days (T06) → corrected and retested | 4c1c712, d334df0 |
| 5 | 1 Dec 2026 | Reproducible installation with Poetry | Wrong file name, blocked `pytest.exe` → corrected and retested | 98ad717, eb3a4da, 364c07a |
| 6 | 6 Dec 2026 | Calendars, capacity table, password change, admin department view and planner accounts, leave day deletion, new design (FR-02, FR-06, NFR-01) | Server errors on invalid month and duplicate department → checks added (T10, T14) | 041e931, b151e20, 6bdb92d |

In Week 8, task deletion and the display of consultant and weekday names were added (2876868). Compared with the plan in Table 5, the consultant calendar was finished in Week 9 instead of Week 6, and Docker and a live deployment were not done because of time.

## 17. Results and Conclusion

### 17.1 Final Requirement Status

*Table 17: Final requirement status*

| Requirement | Implementation | Evidence | Status |
|---|---|---|---|
| FR-01 Login and roles | `main.py`: `login`, `get_user` | T01, T02 | Pass |
| FR-02 Departments | `main.py`: `add_department`, `department_page`, `add_planner` | T14–T17, Figure 6 | Pass |
| FR-03 Add consultant | `main.py`: `add_consultant` | Manual check (Week 5) | Pass |
| FR-04 Add leave days | `main.py`: `add_leave_day`, `delete_leave_day` | T06, T19 | Pass |
| FR-05 Restriction check | `constraints.py`, `main.py` | U01–U06, T04, T05, T08, T11; Figures 2, 3 | Pass |
| FR-06 Consultant calendar | `main.py`: `my_tasks`, `month_view` | T07, T10, Figure 4 | Pass |
| NFR-01 Password hashes | `security.py` | T12, T13 | Pass |
| NFR-02 Department isolation | `find_consultant`, `department_consultants` | T03, T09, T15, T18, T19 | Pass |
| NFR-03 Performance | Planner page, department calendar | P01: < 0.1 s | Pass |

### 17.2 Limitations

- The admin can create planner accounts, but consultant accounts cannot be created in the application; only the demo consultant can log in.
- Tasks and consultants cannot be edited; a wrong task is deleted and assigned again.
- The department calendar shows all consultants together and cannot be filtered by name.
- The installation was tested by myself on Windows only, not by another developer.
- The system runs locally with SQLite and was not deployed to a server.

### 17.3 Conclusion

The objective was a web application that checks a consultant's working days, leave days, weekly limit and monthly budget automatically, so that planners no longer have to remember these restrictions. The delivered system does this for three roles and keeps the data of departments separate. The strongest result is that the restriction check and the department isolation are both covered by automated tests that check the page and the database, and the tests fail when these checks are removed. Planners also see the remaining capacity and a calendar of their department, which makes the restrictions visible before an assignment. The main limitation is that consultant accounts cannot be created yet.

### 17.4 Future Work

1. Consultant accounts: the planner creates a login for each new consultant.
2. Editing of tasks and consultants, and a name filter in the department calendar.
3. Planning directly from the calendar, for example by clicking a day.
4. Deployment with PostgreSQL and Docker.
5. An AI assistant (second term) that manages tasks by chat and uses the same restriction check.

## References

FastAPI. (n.d.-a). *FastAPI*. Retrieved November 13, 2026, from https://fastapi.tiangolo.com/

FastAPI. (n.d.-b). *Templates*. Retrieved November 13, 2026, from https://fastapi.tiangolo.com/advanced/templates/

FastAPI. (n.d.-c). *Testing*. Retrieved November 25, 2026, from https://fastapi.tiangolo.com/tutorial/testing/

Meta Open Source. (n.d.). *Learn React*. Retrieved November 13, 2026, from https://react.dev/learn

Panko, R. R. (2015). What we don't know about spreadsheet errors today: The facts, why we don't believe them, and what we need to do. In *Proceedings of the EuSpRIG 2015 Conference*. European Spreadsheet Risks Interest Group. https://arxiv.org/abs/1602.02601

pytest. (n.d.). *How to use fixtures*. Retrieved November 25, 2026, from https://docs.pytest.org/en/stable/how-to/fixtures.html

Python Poetry. (n.d.). *Basic usage*. Retrieved December 1, 2026, from https://python-poetry.org/docs/basic-usage/

SQLite. (n.d.). *Appropriate uses for SQLite*. Retrieved November 13, 2026, from https://www.sqlite.org/whentouse.html

Van den Bergh, J., Beliën, J., De Bruecker, P., Demeulemeester, E., & De Boeck, L. (2013). Personnel scheduling: A literature review. *European Journal of Operational Research, 226*(3), 367–385. https://doi.org/10.1016/j.ejor.2012.11.029