# Week 5 Progress Log

| Field | Student response |
|---|---|
| Student | Ömer Faruk Soylu |
| Project title | Consultant Management System: Constraint-Aware Scheduling for Departments Working with Consulting Firms |
| Week | 5 |
| Tasks planned | Review the Week 4 prototype; Stage 2: forms to add consultants and leave days; Stage 3: login with three roles, departments and the consultant view; code-quality improvements; report, README and progress log. |
| Tasks completed | Requirement status reviewed (report Table 17). Stage 2: `/consultants` page with two forms, connected to the restriction check. Stage 3: `departments` and `users` tables, login and logout, salted password hashes, role checks on every page, department filter for planners, admin departments page, read-only "My tasks" page. Quality: settings and secrets moved to `.env`; common layout `base.html`; server-side validation. Report chapter 14, README and this log. |
| GitHub commits | [a1b51e4](https://github.com/omerfaruksoylu/consultant-management-system/commit/a1b51e4) feat: add forms to add consultants and leave days (FR-03, FR-04); [0afa240](https://github.com/omerfaruksoylu/consultant-management-system/commit/0afa240) feat: add login with roles, departments and consultant view (FR-01, FR-02, FR-06, NFR-01, NFR-02) |
| Problems encountered | 1) My first test of the "no working day" rule was stopped by the browser because another required field was empty, so the server rule was not tested. 2) The first Stage 3 version generated a random demo password that was printed only once and a new cookie key at every start, so every code change logged the user out. 3) The old database did not contain the new columns after the tables were changed. |
| Solutions attempted | 1) Repeated the test with all required fields filled. 2) Moved the secret key and the demo password to a `.env` file read with python-dotenv; `.env` is excluded from Git and `.env.example` documents the settings. 3) Deleted the development database so it was created again with the new tables. |
| References consulted | FastAPI and Starlette documentation (form data, SessionMiddleware), Jinja2 documentation (template inheritance), Python documentation (`hashlib.pbkdf2_hmac`), python-dotenv documentation. |
| Tests / checks performed | Manual checks with all four users: login with a correct and a wrong password, access to pages of another role, department separation (the IT planner sees only IT consultants), consultant with no working day, leave day blocking a task (report Table 21, Figures 7–12). The 5 automated tests of the restriction check still pass. |
| Report sections updated | New chapter 14: 14.1 Review and plan (Table 17), 14.2 Implementation (Table 18, Figures 7–10), 14.3 System Architecture (Table 19), 14.4 Technology Stack (Table 20), 14.5 Software Quality (Table 21, Figures 11–12), 14.6 Development Stages 2 and 3 (Tables 22–23), 14.7 Limitations and Week 6 plan. |
| Next week plan | Week 6: automated tests for login, roles and department separation; boundary tests for the four restriction types; performance check for NFR-03; fix the duplicate leave day problem. |
| Student sign-off | Ömer Faruk Soylu — 17 November 2026 — latest commit 0afa240 |
| Week 5 demonstration summary | Log in as the IT planner, add a consultant and a leave day, show that a task on the leave day is rejected; log in as the HR planner to show that IT data is not visible; log in as the consultant to show the read-only task list. |
