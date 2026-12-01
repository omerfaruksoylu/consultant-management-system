# Consultant Management System

Graduation Project Report

Student: Ömer Faruk Soylu
Repository: https://github.com/omerfaruksoylu/consultant-management-system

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

Table 2 lists the functional requirements. Each requirement has a priority: Must (required for the first version), Should (important but can come later) or Could (only if time allows).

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
| FR-06 | Show a consultant their own tasks (read-only) | A page that only lists tasks where the consultant id matches the logged-in user |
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

## 13. Implementation

### 13.1 Implementation Overview

In Week 4, I implemented the first working prototype of the system. It covers FR-05, which is the main requirement of the project: the system must reject a task assignment that breaks one of the four restriction types and show the reason. The prototype is a single web page. The planner selects a consultant, enters a date and a task title, and sends the form. The system checks the restrictions. If the assignment is allowed, the task is saved in the database and appears in the task table. If it is not allowed, nothing is saved and the reason is shown on the page.

The prototype has clear boundaries. It has no login, roles or departments yet (FR-01, FR-02, NFR-01, NFR-02). Consultants and leave days cannot be added from the interface yet (FR-03, FR-04); two consultants with invented names ("Ayse Demo" and "Mehmet Demo") and one leave day are added automatically when the application starts for the first time. These parts are planned for Week 5.

### 13.2 Development Environment and Technologies

Table 12 lists the actual tools and versions used in Week 4. The exact package versions are saved in `backend/requirements.txt`, so the same environment can be created on another computer.

*Table 12: Development environment*

| Tool / library | Version | Role in the project |
|---|---|---|
| Windows 11, VS Code | – | Operating system and code editor |
| Python | 3.14.7 | Programming language |
| FastAPI | 0.163.1 | Web framework: receives requests and calls the right function |
| Uvicorn | 0.54.0 | Server that runs the FastAPI application on http://127.0.0.1:8000 |
| SQLAlchemy | 2.1.8 | Connects Python code to the database |
| SQLite | (included in Python) | Database stored in one file, `backend/cms.db` |
| Jinja2 | 3.1.6 | Creates the HTML page from a template and Python data |
| python-multipart | 0.0.34 | Needed by FastAPI to read HTML form data |
| pytest | 9.2.0 | Runs the automated tests |
| Git, GitHub | – | Version control and project history |

All packages are installed in a virtual environment (`backend/venv`), which keeps the project's packages separate from other Python projects on the same computer. The `venv` folder and the database file are excluded from the repository with `.gitignore`. The technology choices follow the decisions in section 12.7 (ADR-01 and ADR-02).

### 13.3 Prototype Implementation

The prototype follows the architecture in section 12.3. Table 13 shows the main files and their responsibilities.

*Table 13: Source files of the prototype*

| File | Responsibility |
|---|---|
| `backend/app/constraints.py` | Restriction check module. The function `check_assignment` checks the four restriction types in order and returns the first one that fails. It has no database or web code, so it can be tested on its own. |
| `backend/app/database.py` | Database connection and three tables: `consultants`, `leave_days` and `tasks`. The tables are created automatically when the application starts. |
| `backend/app/main.py` | FastAPI application. `GET /` shows the page. `POST /tasks` receives the form, reads the consultant's data from the database, calls the restriction check and saves the task if it is allowed. |
| `backend/app/templates/index.html` | Jinja2 template: the form, the result message, the consultant table and the task table. |
| `backend/tests/test_constraints.py` | Five automated tests: one allowed case and one test for each restriction type. |

The flow of one task assignment is the same as in Table 7, without the login and department checks in step 2:

1. **Input:** the planner selects "Ayse Demo", enters 2026-11-17 and the title "Budget check", and clicks "Assign". The browser sends a POST request to `/tasks`.
2. **Processing:** FastAPI converts the form fields into Python values (a number, a date and a text). `main.py` reads the consultant's working days, limits, leave days and existing tasks from SQLite and passes them to `check_assignment`.
3. **Output:** the assignment is allowed, so the task is saved and the page shows "Task assigned to Ayse Demo on 2026-11-17." in a green box (Figure 2). When a restriction is broken, the page shows the reason in a red box (Figures 3 and 4).

![Figure 2](weekly-progress/week-04/04-task-accepted.png)

*Figure 2: An allowed assignment. The task is saved and appears in the task table.*

Figure 2 shows that the whole flow works: the form data reached FastAPI, passed the restriction check and was saved in the database, because the new row appears in the task table.

![Figure 3](weekly-progress/week-04/05-not-working-day.png)

*Figure 3: Rejection because the consultant does not work on Fridays*

![Figure 4](weekly-progress/week-04/05-weekly-limit.png)

*Figure 4: Rejection because the weekly limit (2 days) is already reached*

Figures 3 and 4 show that a rejected assignment is not saved: the task table does not change, and the reason from the restriction check module is displayed to the planner.

The restriction check module was also tested automatically. The output of the test run on my computer was:

```
platform win32 -- Python 3.14.7, pytest-9.2.0, pluggy-1.7.0
configfile: pytest.ini
testpaths: tests
collected 5 items

tests/test_constraints.py::test_allowed PASSED
tests/test_constraints.py::test_non_working_day PASSED
tests/test_constraints.py::test_leave_day PASSED
tests/test_constraints.py::test_weekly_limit PASSED
tests/test_constraints.py::test_monthly_budget PASSED

5 passed in 0.03s
```

**Verification.** Table 14 lists the inputs that I tried in the running application, including normal, boundary and invalid inputs.

*Table 14: Verification of the prototype*

| No | Input | Expected result | Actual result |
|---|---|---|---|
| P01 | Ayse Demo, 2026-11-16 (Monday), "Payroll report review" | Allowed | Allowed, task saved |
| P02 | Ayse Demo, 2026-11-17 (Tuesday), "Budget check" | Allowed (second day of the week) | Allowed, task saved (Figure 2) |
| P03 | Ayse Demo, 2026-11-20 (Friday) | Rejected: non-working day | Rejected: "Consultant does not work on Fridays." (Figure 3) |
| P04 | Ayse Demo, a third day in the same week (boundary: weekly limit is 2) | Rejected: weekly limit | Rejected: "Weekly limit reached (2/2 days)." (Figure 4) |
| P05 | Leave day | Rejected: leave day | Covered by the automated test `test_leave_day` |
| P06 | Mehmet Demo, 2026-11-24, title containing only spaces | Rejected: empty title | **Defect:** the task was saved without a title (Figure 5). Corrected, see section 13.4 (Figure 6). |

### 13.4 Technical Challenges and Solutions

**Challenge 1: Windows blocked a part of SQLAlchemy.** After the database code was added, the application did not start. The error was:

```
from sqlalchemy import select
...
ImportError: DLL load failed while importing _util_cy:
Uygulama Denetimi ilkesi bu dosyayı engelledi.
```

The message means "the Application Control policy blocked this file". SQLAlchemy includes compiled `.pyd` files that make some operations faster, and the Smart App Control feature of Windows on my computer blocked them. I considered two solutions. Turning off Smart App Control was rejected, because it lowers the security of the computer and cannot be turned on again without resetting Windows. Instead, I deleted the eight `.pyd` files inside `venv\Lib\site-packages\sqlalchemy`. SQLAlchemy also contains the same code as normal Python files and uses them when the compiled files are missing. After this, the application started without errors. The cost is a small loss of speed, which is not noticeable with the small amount of data in this project. Because the files come back when the packages are reinstalled, this step was added to the README.

**Challenge 2: A task without a title was accepted (P06).** The title field in the form has the HTML attribute `required`, so an empty field cannot be sent. However, when I typed only spaces, the browser accepted the field as filled, and the task was saved without a visible title (Figure 5). The reason is that Python treats a text that contains only spaces as a non-empty value. I added a check in `main.py` that removes the spaces at the beginning and end of the title (`title.strip()`) and rejects the assignment if nothing remains. The check is done on the server, because the browser check can be bypassed by sending a request without the form. After the fix, the same input is rejected with "Task title cannot be empty." (Figure 6), and normal assignments still work. The fix is in commit `86b5699`.

![Figure 5](weekly-progress/week-04/06-bug-empty-title.png)

*Figure 5: Before the fix. A task containing only spaces as its title was saved (row 2026-11-24).*

![Figure 6](weekly-progress/week-04/07-bug-fixed.png)

*Figure 6: After the fix. The same input is rejected with a clear message.*

### 13.5 Development Process — Stage 1

*Table 15: Development Stage 1 record*

| Field | Description |
|---|---|
| Date | 16 November 2026 |
| Objective | Demonstrate that the selected approach (FastAPI, Jinja2, SQLAlchemy and SQLite) works for the main workflow of the system (FR-05). |
| Implemented feature | Task assignment page: form → restriction check → task saved or rejected with the reason. Database with three tables and demo data. |
| Technical decision | The restriction check is kept in a separate module (`constraints.py`) without database or web code. The web part only reads the data and calls it. This makes the rules testable without starting the server and keeps them in one place. |
| Problem | (1) Windows Smart App Control blocked compiled SQLAlchemy files. (2) A title containing only spaces was accepted. |
| Solution | (1) Removed the compiled files so SQLAlchemy uses its Python versions. (2) Added a server-side check for an empty title. |
| Commits | `1c9b5ac` project set-up; `a556657` restriction check and tests; `a044845` task assignment page; `86b5699` empty title fix |
| Evidence | Figures 2–6, Table 14, test output in section 13.3 |
| Next step | Week 5: forms for adding consultants and leave days, login with three roles and department separation. |

### 13.6 Limitations and Next Steps

The prototype has the following known limitations:

- There is no login, so anyone who opens the page can assign tasks. Roles and departments are planned for Week 5 (FR-01, FR-02, NFR-01, NFR-02).
- Consultants and leave days can only be added in the code (demo data), not from the interface (FR-03, FR-04).
- The task table shows the consultant's id instead of the name.
- If the form is sent with a consultant id that does not exist (possible only without the browser form), the server returns an error (HTTP 500) instead of a clear message. This will be handled in Week 5 as part of input validation.
- Week 5 will continue with the remaining Must requirements. Table 16 shows the status of the requirements at the end of Week 4.

*Table 16: Requirement status at the end of Week 4*

| ID | Week 4 status | Week 5 target |
|---|---|---|
| FR-01 Login and roles | Not implemented | Implement |
| FR-02 Departments | Not implemented | Implement |
| FR-03 Add consultant | Database table ready; no form (demo data only) | Implement the form |
| FR-04 Add leave days | Database table ready; no form (demo data only) | Implement the form |
| FR-05 Restriction check | Implemented and verified | Improve input validation |
| FR-06 Consultant view | Not implemented | Week 5 or 6 |
| NFR-01 Password hashing | Not implemented | Implement with login |
| NFR-02 Department isolation | Not implemented | Implement with departments |
| NFR-03 Performance | Not evaluated | Week 6 |

## 14. Core Implementation (Week 5)

### 14.1 Review of the Week 4 Prototype and Plan

At the end of Week 4, only FR-05 (the restriction check) worked. Table 16 showed that the most important missing parts for the main user scenario were the forms for entering consultants and leave days (FR-03, FR-04), and the login with roles and departments (FR-01, FR-02, NFR-01, NFR-02). Without them, the planner could not enter real data and every user could see and change everything. Based on this, I planned Week 5 in this order: first data entry (Stage 2), then login, roles and department separation (Stage 3), and finally code-quality improvements. Table 17 shows the status of the requirements at the end of Week 5.

*Table 17: Requirement status at the end of Week 5*

| ID | Week 4 status | Week 5 result |
|---|---|---|
| FR-01 Login and roles | Not implemented | Implemented (Stage 3): admin, planner, consultant |
| FR-02 Departments | Not implemented | Implemented (Stage 3): the admin adds departments; each planner and consultant belongs to one |
| FR-03 Add consultant | Demo data only | Implemented (Stage 2) |
| FR-04 Add leave days | Demo data only | Implemented (Stage 2) |
| FR-05 Restriction check | Implemented | Unchanged; now also works with data entered through the forms |
| FR-06 Consultant view | Not implemented | Implemented (Stage 3): read-only list of the consultant's own tasks |
| NFR-01 Password hashing | Not implemented | Implemented: salted PBKDF2-SHA256 hashes |
| NFR-02 Department isolation | Not implemented | Implemented: a planner only sees and changes the data of his or her department |
| NFR-03 Performance | Not evaluated | Planned for Week 6 |

### 14.2 Implementation

**Stage 2 — data entry.** A new page, `/consultants`, contains two forms. The first form adds a consultant with a name, working days (check boxes Monday–Friday), a weekly limit and a monthly budget. The second form adds a leave day for a selected consultant. Both forms are processed in `main.py` and saved in the existing SQLite tables. The important result is that data entered through the forms is used directly by the restriction check from Week 4. Figure 7 shows a new consultant, "Zeynep Demo", added through the form. After a leave day on 2026-11-26 was added for her, an assignment on that day was rejected (Figure 8).

![Figure 7](weekly-progress/week-05/01-consultant-added.png)

*Figure 7: Stage 2. A consultant added through the form appears in the table.*

![Figure 8](weekly-progress/week-05/03-leave-day-blocks-task.png)

*Figure 8: Stage 2. A leave day entered through the form blocks a task assignment.*

**Stage 3 — login, roles and departments.** Stage 3 connects the parts of the system into the workflow described in the Week 3 architecture (Table 7): login → role and department check → restriction check → database → page. Two tables were added: `departments` and `users`. Each user has a role. A planner belongs to a department, and a consultant user is linked to a consultant record. After a successful login, the server stores the user's id in a signed cookie. On every request, the function `get_user` reads the cookie and checks the role. A user who opens a page of another role is sent to his or her own home page, and a visitor who is not logged in is sent to the login page. The planner's lists contain only the consultants of the planner's department, and the function `find_consultant` rejects a consultant from another department even if the request is sent without the form. The admin manages departments, and a consultant sees a read-only list of his or her own tasks. Figure 10 shows the planner of the IT department, who sees only the IT consultant.

![Figure 9](weekly-progress/week-05/05-login-page.png)

*Figure 9: Stage 3. The login page shown to a visitor who is not logged in*

![Figure 10](weekly-progress/week-05/07-planner-it.png)

*Figure 10: Stage 3. The IT planner sees only the consultants of the IT department.*

**How Stage 3 differs from Stage 2.** Stage 2 added one new capability (entering data) to the existing page. Stage 3 changed how the whole system works: every page now depends on who the user is, and the same data is shown differently to the three roles and to different departments. It also completes all the Must requirements of the first version.

Table 18 lists the files of the system at the end of Week 5.

*Table 18: Source files at the end of Week 5*

| File | Responsibility | Changed in |
|---|---|---|
| `app/constraints.py` | Restriction check (four restriction types) | Week 4, not changed |
| `app/database.py` | SQLite connection and five tables: departments, users, consultants, leave_days, tasks | Week 4, Stage 3 |
| `app/security.py` | Password hashing and verification | Stage 3 (new) |
| `app/main.py` | Pages and form handling: login, departments, consultants and leave days, task assignment, own tasks; role and department checks | Week 4, Stages 2 and 3 |
| `app/templates/base.html` | Common layout: menu, style, message box | Stage 3 (new) |
| `app/templates/*.html` | One template per page: login, departments, consultants, index (task assignment), my_tasks | Stages 2 and 3 |
| `.env.example` | List of required settings without real values | Stage 3 (new) |

### 14.3 System Architecture

The implemented system follows the architecture of Figure 1 (section 12.3), so the diagram did not need to be changed. Table 19 compares the planned and the implemented components.

*Table 19: Planned and implemented architecture*

| Component | Week 3 design | Current state |
|---|---|---|
| Web browser | Shows HTML pages and sends forms | Implemented as designed |
| FastAPI application: login and department check | Planned | Implemented in Stage 3 (`get_user`, `find_consultant`) |
| FastAPI application: restriction check | Planned | Implemented in Week 4 as a separate module (`constraints.py`) |
| FastAPI application: Jinja2 templates | Planned | Implemented; in Stage 3 a common layout (`base.html`) was added |
| SQLite database (SQLAlchemy) | Five tables (Table 8) | Implemented with the same five tables |
| Password hashing | Library not decided | Implemented with the Python standard library (`hashlib`) instead of an external library; see section 14.4 |
| Settings and secrets | Not part of the diagram | Added: `.env` file outside the repository; see section 14.5 |

The only change in the data flow is that the login information is kept in a signed cookie in the browser between requests. This does not add a new component, because the cookie is created and checked inside the FastAPI application.

### 14.4 Technology Stack

Table 20 adds the technologies introduced in Week 5 to the environment in Table 12.

*Table 20: Technologies added in Week 5*

| Technology | Role | Reason for the choice |
|---|---|---|
| `hashlib.pbkdf2_hmac` (Python standard library) | Password hashing with a random salt per user | No extra package is needed. Packages such as bcrypt contain compiled files, and compiled SQLAlchemy files were already blocked by Windows on my computer (section 13.4). |
| Starlette `SessionMiddleware` with itsdangerous 2.2.0 | Signed login cookie | Included in FastAPI's base framework; itsdangerous is pure Python. |
| python-dotenv 1.2.4 | Reads settings from the `.env` file | Keeps the secret key and the demo password out of the source code and out of GitHub. |
| Jinja2 template inheritance | Common page layout | Already part of Jinja2; removes repeated HTML. |

### 14.5 Software Quality

**Modularity and separation of concerns.** Each file has one responsibility (Table 18). The restriction rules (`constraints.py`) contain no web or database code, password handling is in `security.py`, and the database tables are in `database.py`. `main.py` connects them: it reads the form, checks the user, calls the rules and returns a page.

**Improvement 1 — configuration and secrets.** The first Stage 3 version created a random demo password when the database was created and printed it once in the terminal, and it used a new random cookie key at every start. When testing it, I found this confusing: the password was easy to miss, and with `--reload` every code change logged the user out. I moved both values into a `.env` file that is read with python-dotenv. The `.env` file is excluded by `.gitignore`, and `.env.example` shows which settings are needed. If the settings are missing, the application stops with a clear message instead of starting with unsafe defaults:

```
RuntimeError: Missing settings: copy .env.example to .env and fill in the values.
```

**Improvement 2 — less repeated code.** Before Stage 3, every template contained its own copy of the style, the menu and the message box. With six pages and a menu that depends on the user's role, this would have meant changing the same lines in every file. I moved these parts into `base.html`; every page now only contains its own content (`{% extends "base.html" %}`).

**Input validation and error handling.** Validation is done in two layers. The browser blocks empty required fields (`required`), and the server checks the rules that the browser cannot check or that can be bypassed. Table 21 lists the invalid inputs that I tried.

*Table 21: Invalid inputs and error conditions*

| Input | Result |
|---|---|
| New consultant without any working day | "Rejected: Select at least one working day." (Figure 11) |
| New consultant with a name of spaces, or limits below 1 | "Rejected: Name cannot be empty." / "Rejected: Limits must be at least 1 day." |
| Wrong password | "Wrong username or password." (Figure 12) |
| Page opened without login | Redirect to the login page |
| Consultant user opens a planner page | Redirect to "My tasks" |
| Planner sends a consultant id of another department | "Rejected: Consultant not found in your department." (this also removes the HTTP 500 error from section 13.6) |
| Missing `.env` settings | The application stops with the message shown above |

![Figure 11](weekly-progress/week-05/04-no-working-day.png)

*Figure 11: Server-side validation. A consultant without working days is rejected.*

![Figure 12](weekly-progress/week-05/06-wrong-password.png)

*Figure 12: A login with a wrong password is rejected.*

### 14.6 Development Process — Stages 2 and 3

*Table 22: Development Stage 2 record*

| Field | Description |
|---|---|
| Date | 16 November 2026 |
| Objective | Allow the planner to enter consultants and leave days instead of using demo data in the code. |
| Requirement IDs | FR-03, FR-04 |
| Implemented functionality | `/consultants` page with a form to add a consultant (name, working days, weekly limit, monthly budget) and a form to add a leave day; tables of consultants and leave days. |
| Main files | `app/main.py` (`add_consultant`, `add_leave_day`), `app/templates/consultants.html` |
| Engineering decision | Working days are stored in the same text format as before (for example "0,3"), so the Week 4 restriction check works with the new data without any change. |
| Technical problem | When a required field was left empty, the browser stopped the form before it reached the server, so my first test of the "no working day" rule did not test the server code at all. |
| Solution | I repeated the test with all required fields filled and no working day selected; the server then rejected the input with its own message (Figure 11). |
| Evidence | Figures 7, 8 and 11 |
| GitHub commit | [a1b51e4](https://github.com/omerfaruksoylu/consultant-management-system/commit/a1b51e4) |
| Next step | Login, roles and departments (Stage 3) |

*Table 23: Development Stage 3 record*

| Field | Description |
|---|---|
| Date | 16–17 November 2026 |
| Objective | Connect the components into the planned workflow: only logged-in users with the correct role can use a page, and each planner works only with his or her department. |
| Requirement IDs | FR-01, FR-02, FR-06, NFR-01, NFR-02 |
| Implemented functionality | Login and logout; three roles; departments page for the admin; department filter for planners; read-only "My tasks" page for consultants; salted password hashes. |
| Main files | `app/security.py`, `app/database.py` (`Department`, `User`), `app/main.py` (`login`, `get_user`, `go_home`, `find_consultant`, `my_tasks`), `app/templates/base.html`, `login.html`, `departments.html`, `my_tasks.html` |
| Engineering decision | Password hashing with the standard library instead of an external package, to avoid another compiled package being blocked by Windows (section 14.4). |
| Technical problem | (1) The randomly generated demo password and cookie key were hard to use (section 14.5). (2) The existing `cms.db` did not have the new columns, because `create_all` only creates missing tables and does not change existing ones. |
| Solution | (1) Settings moved to `.env`. (2) The development database was deleted and created again. A migration tool will be considered if the data must be kept in the future. |
| Evidence | Figures 9, 10 and 12, Table 21 |
| GitHub commit | [0afa240](https://github.com/omerfaruksoylu/consultant-management-system/commit/0afa240) |
| Next step | Week 6: systematic testing of roles, department separation and the restriction check |

### 14.7 Limitations and Week 6 Plan

Known limitations at the end of Week 5:

- The same leave day can be added twice for a consultant. It does not change the result of the restriction check, but it creates a duplicate row.
- All demo users share one password from `.env`, and there is no page to create users or change passwords.
- Tables show consultant ids and working-day numbers (for example "0,3") instead of names.
- Only the restriction check has automated tests; the pages, roles and department separation were checked manually.

In Week 6, I plan to test systematically: automated tests for login and roles, a test that a planner cannot see or change another department's data, boundary tests for the four restriction types, and a simple performance check for NFR-03.

## 15. Testing and Validation (Week 6)

### 15.1 Testing Methodology

**Features and requirements to validate.** I tested the requirements implemented in Weeks 4 and 5. The tests focus on the behaviour that matters most for the users: who may do what (FR-01, NFR-02), whether the restriction check accepts and rejects the right assignments (FR-05, US-01), whether data entry works correctly (FR-04), and whether a consultant sees only his or her own tasks (FR-06, US-03). NFR-03 (performance) is checked with a measurement. FR-03 was already checked manually in Week 5 (Figures 7 and 11). FR-02 and NFR-01 are implemented but were not tested separately; this is recorded as a limitation in section 15.7.

**Selected methods.** Table 24 shows the three methods used. Hardware, sensor and model tests do not apply to this project. Following the guidance that test quality and traceability matter more than the number of tests, I wrote one test per important behaviour and linked each test to a requirement.

*Table 24: Testing methods*

| Method | What is tested | Reason |
|---|---|---|
| Unit tests | `check_assignment` in `constraints.py` | The rules are the core of the system and have no web or database code, so they can be tested quickly and alone. These five tests exist since Week 4. |
| System tests over HTTP | The whole application: login, role and department checks, forms, restriction check, database and the returned page | Most requirements describe what a user may or may not do. The tests send the same requests as a browser and check both the page and the database. |
| Performance test | Loading time of the planner's page with a large department | NFR-03 sets a time limit that can only be checked by measuring it. |

**Tools and environment.** All tests use pytest 9.2.0 on Windows with Python 3.14.7, on my development laptop. The system tests use FastAPI's `TestClient`, which sends HTTP requests directly to the application without starting the server (FastAPI, n.d.-c). It needs the package httpx2, which was added to `requirements.txt`.

**Test isolation.** The application always used the database file `cms.db`. Because each test deletes and recreates the tables, running the tests would have deleted the developer's data. I made the database location configurable with the setting `CMS_DATABASE_URL` (default: `cms.db`). The file `tests/conftest.py` sets it to a separate file, `cms_test.db`, and also gives the tests their own secret key and demo password, so the tests do not need the `.env` file. A pytest fixture (pytest, n.d.) creates the tables again with the same demo data before every test, so each test starts from the same known state and does not depend on the others.

**Test-case design.** Each system test follows the same pattern: log in as a given user, send a form, check the message on the page, and check whether the database changed. Checking the database is important: a rejected request must not save anything, even if the message looks correct.

### 15.2 Test Cases and Results

Table 25 lists the test cases. "Actual result" is the result of the final run after the correction described in section 15.4.

*Table 25: Test cases and results*

| ID | Component / objective | Input | Expected result | Actual result | Status |
|---|---|---|---|---|---|
| U01–U05 | Restriction check (unit) | Allowed day; Friday; leave day; third day in a week (limit 2); fourth day in a month (budget 3) | One allowed; four rejections | As expected | PASS |
| T01 | Login: reject invalid credentials (FR-01) | planner_it with a wrong password | "Wrong username or password."; no access afterwards | Message shown; the next request was redirected to /login | PASS |
| T02 | Role check (FR-01) | User ayse (consultant) opens the planner page and sends a task form | Redirect to /my-tasks; no task saved | Redirect; 0 tasks in the database | PASS |
| T03 | Department isolation (NFR-02) | planner_hr sends a task for Ayse (IT department) | Rejected; nothing saved | "Consultant not found in your department."; 0 tasks | PASS |
| T04 | Allowed assignment (FR-05) | Ayse, Monday 2026-11-16 | Saved and confirmed | "Task assigned to Ayse Demo on 2026-11-16."; 1 task | PASS |
| T05 | Leave day (FR-05, US-01) | Ayse, 2026-11-18 (her leave day) | Rejected with the reason; not saved | "Consultant is on leave on 2026-11-18"; 0 tasks | PASS |
| T06 | Duplicate leave day (FR-04) | The same leave day (2026-11-23) twice | Second request rejected; only one new row | First run: accepted twice, two rows (FAIL). After correction: "Rejected: 2026-11-23 is already a leave day." | FAIL → PASS |
| T07 | Consultant view (FR-06, US-03) | Tasks for Ayse and for Mehmet; Ayse opens "My tasks" | Only her own task is shown | "Ayse task" shown, "Mehmet task" not shown | PASS |
| P01 | Performance (NFR-03) | 51 consultants in one department, 1,050 tasks in November | Planner page loads in under 2 s | 0.030 s | PASS |

The final run on my computer (header lines shortened):

```
platform win32 -- Python 3.14.7, pytest-9.2.0, pluggy-1.7.0
configfile: pytest.ini
testpaths: tests
collected 13 items

tests/test_constraints.py::test_allowed PASSED
tests/test_constraints.py::test_non_working_day PASSED
tests/test_constraints.py::test_leave_day PASSED
tests/test_constraints.py::test_weekly_limit PASSED
tests/test_constraints.py::test_monthly_budget PASSED
tests/test_performance.py::test_P01_department_page_with_50_consultants_loads_within_2_seconds PASSED
tests/test_web.py::test_T01_wrong_password_is_rejected PASSED
tests/test_web.py::test_T02_consultant_cannot_use_planner_pages PASSED
tests/test_web.py::test_T03_planner_cannot_assign_to_other_department PASSED
tests/test_web.py::test_T04_allowed_assignment_is_saved PASSED
tests/test_web.py::test_T05_leave_day_is_rejected PASSED
tests/test_web.py::test_T06_same_leave_day_cannot_be_added_twice PASSED
tests/test_web.py::test_T07_consultant_sees_only_own_tasks PASSED

13 passed in 4.36s
```

### 15.3 Validation

Table 26 shows the evidence for each requirement. Seven of the nine requirements are supported by a passing test or by the manual checks of Week 5. FR-02 and NFR-01 work in every test, because all tests log in with hashed passwords and use the two demo departments, but no test checks them directly.

*Table 26: Requirements and their evidence*

| Requirement | Evidence | Result |
|---|---|---|
| FR-01 Login and roles | T01, T02 | Validated |
| FR-02 Departments | Implemented (section 14.2); used by every test through the demo departments IT and HR | Not tested separately |
| FR-03 Add consultant | Manual check, Week 5 (Figures 7, 11) | Validated manually |
| FR-04 Add leave days | T06; Week 5 (Figure 8) | Validated after the correction in section 15.4 |
| FR-05 Restriction check | U01–U05, T04, T05 | Validated |
| FR-06 Consultant view | T07 | Validated; the view is a list, not a calendar (section 15.7) |
| NFR-01 Password hashing | Implemented in `security.py` (section 14.4); every login in T01–T07 uses the hashed passwords | Not tested separately |
| NFR-02 Department isolation | T03; Week 5 (Figure 10) | Validated |
| NFR-03 Performance | P01 | Validated on the development laptop (0.030 s) |

To check that the tests can really detect errors, I changed the code on purpose and ran the tests again. When the department check in `find_consultant` was removed, T03 failed. When the role check in `get_user` was removed, T02 failed. After the code was restored, all tests passed. This shows that the tests for NFR-02 and FR-01 would detect these errors if they were introduced by a later change.

### 15.4 Failure, Diagnosis, Correction and Retest

**Failure.** The first run of the new tests ended with "1 failed, 12 passed". T06 failed:

```
tests/test_web.py::test_T06_same_leave_day_cannot_be_added_twice FAILED
>       assert "already a leave day" in page.text
...   <p class="ok">Leave day 2026-11-23 added.</p>
...   <tr><td>2026-11-23</td><td>1</td></tr>
...   <tr><td>2026-11-23</td><td>1</td></tr>
1 failed, 12 passed in 4.74s
```

**Diagnosis.** The output shows that the second request also returned the success message, and that the leave-day table contained 2026-11-23 twice. The function `add_leave_day` in `main.py` checked that the consultant belonged to the planner's department, but did not check whether the leave day already existed, and the database table has no rule against duplicates. This had been recorded as a known limitation in section 14.7; the test made it reproducible.

**Correction.** Before saving, `add_leave_day` now searches for a leave day with the same consultant and date. If one exists, nothing is saved and the planner sees "Rejected: 2026-11-23 is already a leave day."

**Retest.** I ran the complete test suite again: all 13 tests passed (section 15.2). The failing test was committed first ([4c1c712](https://github.com/omerfaruksoylu/consultant-management-system/commit/4c1c712)) and the correction separately ([d334df0](https://github.com/omerfaruksoylu/consultant-management-system/commit/d334df0)), so the history shows the failure and the fix.

### 15.5 Experimental Results

The performance test P01 adds 50 consultants to the IT department and gives each of them a task on every working day of November 2026 (1,050 tasks). It then logs in as the IT planner and measures the time to load the task page. NFR-03 requires less than 2 seconds. The measured time on my laptop was:

```
NFR-03: 1050 tasks of 51 consultants loaded in 0.030 s
```

This is far below the limit. The measurement includes reading the data from SQLite and building the page with the template, but not the time the browser needs to draw the page, because the test client does not draw pages.

### 15.6 Development Process — Stage 4

*Table 27: Development Stage 4 record (Testing and Correction)*

| Field | Description |
|---|---|
| Date and objective | 1 December 2026. Validate the implemented requirements with repeatable automated tests and correct the failures found. |
| Functionality and technical decision | 7 system tests over HTTP, 5 unit tests and 1 performance test. I chose system tests over HTTP because most requirements describe what a user may do; one HTTP request checks the login, role check, form handling, restriction check and database together. The tests use a separate database so that they are repeatable and never change the development data. |
| Problem and solution | (1) T06 failed: the same leave day could be saved twice, because `add_leave_day` did not look for an existing leave day. I added the check and reran the suite: 13/13 passed. (2) The tests would have deleted the development database; the database location was made configurable. |
| Evidence and GitHub commits | Test output in sections 15.2 and 15.4; tests [4c1c712](https://github.com/omerfaruksoylu/consultant-management-system/commit/4c1c712); correction [d334df0](https://github.com/omerfaruksoylu/consultant-management-system/commit/d334df0) |
| Next step | Week 7: dependency management, installation guide and a clean-installation test. |

### 15.7 Remaining Limitations

- FR-06 asks for a calendar; the consultant sees a list of tasks sorted by date. It contains the same information, but it is not a calendar view.
- FR-02 (adding departments) and NFR-01 (password storage) have no separate tests. FR-03 was checked only manually (Week 5).
- The pages were tested through HTTP, not in a real browser. Browser behaviour such as the `required` form attribute was checked manually in Weeks 4 and 5.
- An invalid date sent without the form (for example "2026-13-01") is rejected by FastAPI with a technical error response (HTTP 422) instead of a friendly message. With the browser's date field this input cannot be entered.

## 16. Reproducibility, Installation and Integration (Week 7)

### 16.1 Integration of the Components

All components were already connected at the end of Week 5, and the system tests of Week 6 exercise them together: each test sends an HTTP request from the browser side through FastAPI, the login, role and department checks, the restriction check module and SQLAlchemy to the SQLite database, and checks the page that Jinja2 builds from the result. The architecture in Figure 1 therefore did not change in Week 7. The work of this week concentrated on making the integrated system installable by another developer.

### 16.2 Dependencies and Configuration

Until Week 6, the dependencies were installed with pip from `requirements.txt`, which was created with `pip freeze`. This file had two weaknesses: it mixed the packages needed to run the application with the test tools, and it was a plain list of the packages on my computer rather than a description of what the project needs. In Week 7, I moved the dependency management to Poetry (Python Poetry, n.d.). The direct dependencies and their allowed version ranges are written in `backend/pyproject.toml`; the test tools pytest and httpx2 are in a separate development group. Poetry resolves all packages and writes their exact versions into `backend/poetry.lock`, so `poetry install` installs the same versions on every computer. The setting in `backend/poetry.toml` places the virtual environment in `backend/.venv`, which is excluded from Git. `requirements.txt` and the old `venv` folder were removed, so that there is only one source of dependency information. Table 28 lists the environment that was tested.

*Table 28: Tested environment and dependencies*

| Item | Version or file |
|---|---|
| Operating system | Windows 11 |
| Python | 3.14.7 |
| Poetry | 2.5.1 |
| Application libraries (from `poetry.lock`) | FastAPI 0.163.2, Uvicorn 0.54.0, SQLAlchemy 2.1.9, Jinja2 3.1.6, python-multipart 0.0.34, itsdangerous 2.2.0, python-dotenv 1.2.4 |
| Test tools (development group) | pytest 9.2.0, httpx2 2.17.0 |
| Configuration | `.env` created from `.env.example` (secret key and demo password); not in Git |
| Sample data | Created automatically on the first start: departments IT and HR, two consultants, four users |
| Commands | Install `poetry install`; run `poetry run python -m uvicorn app.main:app`; test `poetry run python -m pytest` |

### 16.3 Installation Guide

The README was rewritten as a step-by-step installation guide: prerequisites with the tested versions, cloning, `poetry install`, creating and filling in `.env`, starting the server with the expected terminal output, an example use case, running the tests, and a table of common installation problems with their solutions. The guide is not repeated here; it is in the `README.md` file of the repository.

### 16.4 Reproducibility Test

**Method.** To check that the README is sufficient, I cloned the repository into a new, empty folder on my laptop and followed the instructions step by step. A separate folder was necessary because my development folder already contained `.env`, `.venv` and `cms.db`, which could hide missing files or steps. No other student was available to repeat the test, so this is recorded as a limitation (section 16.7). After the problems were corrected, I repeated the test in a second new folder with the latest commit. Table 29 shows the results of both runs.

*Table 29: Reproducibility test results (Windows 11, Python 3.14.7, Poetry 2.5.1, 1 December 2026)*

| ID | Operation | Expected result | First run (commit 98ad717) | Retest (commit 364c07a) |
|---|---|---|---|---|
| R01 | Clone repository | Repository downloaded | Pass | Pass |
| R02 | Install dependencies (`poetry install`) | Installation completes | Pass: 29 packages installed from the lock file | Pass |
| R03 | Configure (`copy .env.example .env`) | Settings file created | **Fail**: "The system cannot find the file specified"; the file in the repository was named `env.example` | Pass |
| R04 | Start the server | System starts | Pass (after creating `.env` by hand) | Pass |
| R05 | Main use case | Rejected and accepted assignments | Pass: tasks saved and shown | Pass (Figures 13 and 14) |
| R06 | Run the tests (`poetry run pytest`) | 13 tests pass | **Fail**: `pytest.exe` "was blocked by your organization's Device Guard policy"; with `python -m pytest`: 13 passed | Pass: 13 passed |

![Figure 13](weekly-progress/week-07/01-clean-install-rejected.png)

*Figure 13: Retest on a fresh clone. An assignment on a Thursday is rejected.*

![Figure 14](weekly-progress/week-07/02-clean-install-accepted.png)

*Figure 14: Retest on a fresh clone. An assignment on a Wednesday is saved; the empty table before it shows that the installation started without data.*

Figures 13 and 14 show the main use case on the fresh installation: the restriction check rejects a day on which the consultant does not work and saves an allowed day.

### 16.5 Problems, Diagnosis and Corrections

**Problem 1 — wrong file name (R03).** The copy command failed, and `dir /a` showed that the example settings file was called `env.example` instead of `.env.example`. The leading dot had been lost when the file was saved on Windows. On my development computer the problem was invisible, because `.env` had been created by hand; it could only be found from a fresh clone. I renamed the file with `git mv` (commit [eb3a4da](https://github.com/omerfaruksoylu/consultant-management-system/commit/eb3a4da)). In the retest, the copy command worked.

**Problem 2 — blocked test launcher (R06).** During installation, Poetry creates small launcher programs such as `.venv\Scripts\pytest.exe`. Windows application control (Smart App Control, reported as "Device Guard") blocked this new, unsigned program in the fresh folder, although the same command had worked in my development folder. Running the tool through the Python interpreter, `poetry run python -m pytest`, does not use the launcher, and all 13 tests passed. I changed all commands in the README to the `python -m` form and added the error to the table of common problems (commit [364c07a](https://github.com/omerfaruksoylu/consultant-management-system/commit/364c07a)). In the retest, the tests passed with the documented command.

**Observation — compiled SQLAlchemy files.** In Week 4, Windows blocked the compiled `.pyd` files of SQLAlchemy 2.1.8 (section 13.4). With SQLAlchemy 2.1.9, installed by Poetry in Week 7, the compiled file was loaded without being blocked; I checked this by printing the file that Python loaded (`...\sqlalchemy\sql\_util_cy.cp314-win_amd64.pyd`). The workaround remains in the README as a possible problem on other computers.

### 16.6 Development Process — Stage 5

*Table 30: Development Stage 5 record (Integrated and reproducible system)*

| Field | Description |
|---|---|
| Date and objective | 1 December 2026. Make the integrated system installable and runnable by another developer using only the repository and the README. |
| Integrated components | Browser, FastAPI application (login, roles, departments, restriction check, Jinja2 pages), SQLAlchemy and SQLite, configuration through `.env`, automated tests. |
| Technical decision | Dependencies managed with Poetry: one `pyproject.toml` with separate application and development groups, and a lock file with exact versions. Commands documented as `poetry run python -m ...` so that they also work where Windows blocks launcher programs. The architecture did not change. |
| Problem and solution | (1) `env.example` had the wrong name → renamed. (2) `pytest.exe` blocked by Windows → `python -m pytest` in the README. Both found only in a fresh clone. |
| Evidence and test results | Table 29, Figures 13 and 14, terminal outputs of both runs. |
| GitHub commit links | [98ad717](https://github.com/omerfaruksoylu/consultant-management-system/commit/98ad717) Poetry; [eb3a4da](https://github.com/omerfaruksoylu/consultant-management-system/commit/eb3a4da) file name fix; [364c07a](https://github.com/omerfaruksoylu/consultant-management-system/commit/364c07a) installation guide |
| Limitations and next step | No peer test; tested only on Windows 11. Next: complete the report and the README for the final review (Week 8). |

### 16.7 Answers to the Week 7 Questions

**1. What does software reproducibility mean, and why is it important?** Software reproducibility means that another person can follow the same steps on another computer, or even another operating system, and get the same result. It is important because a project that only works on the developer's own computer cannot be used, tested or continued by anyone else.

**2. What dependencies are necessary to run your project?** The project needs Python, Poetry and Git. I manage all libraries with Poetry, and `poetry.lock` keeps their exact versions. A `.env` file is also required.

**3. How do the main components of your system communicate?** The browser sends a form to FastAPI over HTTP. FastAPI checks the user's login, role and department, then runs the restriction check. It reads and saves data in SQLite through SQLAlchemy. Finally, Jinja2 builds the HTML page that is sent back to the browser.

**4. What steps must another developer follow to install your project?** Install Python, Poetry and Git; clone the repository and go to the `backend` folder; run `poetry install`; copy `.env.example` to `.env` and fill in the two values; start the server with `poetry run python -m uvicorn app.main:app` and log in; run the tests with `poetry run python -m pytest`.

**5. What integration or installation problems did you encounter?** I had two problems on Windows. First, Windows blocked the compiled `.pyd` files of SQLAlchemy, so I deleted them and SQLAlchemy used its normal Python files instead. Second, Windows Device Guard blocked `pytest.exe` in a fresh installation, so I changed the commands to `python -m pytest`.

**6. How did you verify that the integrated system works correctly?** I ran the 13 automated tests and they all passed. I also tested the main use case by hand. Finally, I installed the project again from a fresh clone and repeated the tests.

**7. What would happen if someone downloaded your repository today?** If they follow the README, they can install and run the project, log in and run the tests. They only need Python and Poetry, and they must create their own `.env` file, because it is not in the repository for security reasons. The system starts with demo data, not real company data.

**8. What improvements are still necessary before the final demonstration?** Tasks cannot be deleted or edited yet. The consultant sees a list of tasks instead of a calendar. Adding departments and password storage still need their own tests.

### 16.8 Limitations

- The reproducibility test was done by me, not by another student, and only on Windows 11.
- The installation requires Poetry, which is one more tool to install than plain pip.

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