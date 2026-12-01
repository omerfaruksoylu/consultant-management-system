# Week 6 Student Report Sheet — Testing and Validation

| Field | Student response |
|---|---|
| Student | Ömer Faruk Soylu |
| Project title | Consultant Management System: Constraint-Aware Scheduling for Departments Working with Consulting Firms |
| GitHub URL | https://github.com/omerfaruksoylu/consultant-management-system |
| Week 6 dates | 25 November – 1 December 2026 |
| Features tested / requirements checked | FR-01 login and roles, FR-04 leave days, FR-05 restriction check, FR-06 consultant view, NFR-02 department isolation, NFR-03 performance; acceptance criteria of US-01 and US-03. FR-02 and NFR-01 are used by all tests but not tested separately. |
| Testing methods and justification | Unit tests for the restriction rules (independent of web and database code); system tests that send real HTTP requests with FastAPI's TestClient, because most requirements describe what a user may or may not do; one performance test for the time limit of NFR-03. Tool: pytest 9.2.0. The tests use a separate database (`cms_test.db`) that is created again before every test. |
| Key results, failures and corrections | First run: 1 failed, 12 passed. T06 failed: the same leave day was saved twice, because `add_leave_day` did not check for an existing leave day. I added the check and reran all tests: 13 passed. NFR-03: 0.030 s (limit 2 s). Deliberately removing the department check made T03 fail, and removing the role check made T02 fail. |
| Links to evidence and bug-fix commits | Results: report sections 15.2 and 15.4 (Tables 25–27). Tests: https://github.com/omerfaruksoylu/consultant-management-system/commit/4c1c712. Correction: https://github.com/omerfaruksoylu/consultant-management-system/commit/d334df0 |
| Problems encountered | 1) Duplicate leave days (T06). 2) The tests would have deleted the development database. |
| Solutions | 1) Check for an existing leave day before saving; retest passed. 2) New setting `CMS_DATABASE_URL`; the tests set it to `cms_test.db` in `tests/conftest.py`. |
| References consulted | pytest documentation (fixtures, conftest.py); FastAPI documentation (Testing). |
| Report sections updated | New chapter 15: Testing Methodology (Table 24), Test Cases and Results (Table 25), Validation (Table 26), Failure–Diagnosis–Correction–Retest, Experimental Results, Development Stage 4 (Table 27), Remaining Limitations. |
| Next week plan | Week 7: dependency management (Poetry), installation guide and a clean-installation test. |
