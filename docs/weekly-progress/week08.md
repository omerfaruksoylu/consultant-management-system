# Week 8 Progress Log — Report Completion and Professional GitHub Portfolio

| Field | Student response |
|---|---|
| Student | Ömer Faruk Soylu |
| Project title | Consultant Management System: Constraint-Aware Scheduling for Departments Working with Consulting Firms |
| GitHub URL | https://github.com/omerfaruksoylu/consultant-management-system |
| Week 8 date | 1–2 December 2026 |
| Updated report sections | Abstract (new). Chapters 13–16 (Weeks 4–7) shortened into one implementation, testing, installation and development-process description; the five development stages are summarised in Table 16. New chapter 17: Final Requirement Status (Table 17), Limitations, Conclusion, Future Work. References checked and sorted. |
| Technical consistency | Each requirement was compared with the code and the evidence (Table 17). FR-06 is recorded as Partial (list instead of calendar); the missing admin function for creating planner accounts is recorded as a limitation. The architecture of Figure 1 still matches the implemented system, so it was not changed. |
| Code changes | Delete button for tasks (only within the planner's department); consultant names and weekday names instead of numbers; two new system tests (T08, T09). 15 tests pass on Windows. |
| Key commits | [2876868](https://github.com/omerfaruksoylu/consultant-management-system/commit/2876868) feat: delete tasks and show consultant names and weekday names |
| Repository clean-up | README rewritten with the recommended sections (overview, problem, objectives, features, architecture, technology stack, installation, configuration, running, tests, troubleshooting, usage, screenshots, structure, limitations, future improvements, author, references). Wrongly named screenshots renamed. History checked: no `.env`, database files or real passwords were ever committed. |
| Remaining limitations | No user management (only demo users can log in); list instead of calendar for consultants; no editing of tasks, consultants or leave days; FR-02 checked only manually and NFR-01 not tested separately; clean-installation test only by myself on Windows. |
| Week 9 plan | Final technical audit on a fresh clone; rehearse the demonstration of the main use case; prepare the technical pitch, CV entry and LinkedIn draft; final report PDF for 7 December. |