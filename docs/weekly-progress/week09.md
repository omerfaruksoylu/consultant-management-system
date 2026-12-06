# Week 9 Progress Log

| Field | Student response |
|---|---|
| Student | Ömer Faruk Soylu |
| Project title | Consultant Management System: Constraint-Aware Scheduling for Departments Working with Consulting Firms |
| GitHub URL | https://github.com/omerfaruksoylu/consultant-management-system |
| Week 9 date | 6 December 2026 |
| Work completed | Consultant calendar (FR-06 now complete); capacity table for planners; department calendar for planners; admin department view with tabs and planner accounts, so a new department can be used; password change for every user; deletion of leave days; new page design with Pico CSS. |
| Key commits | [041e931](https://github.com/omerfaruksoylu/consultant-management-system/commit/041e931) calendar, capacity table and design; [b151e20](https://github.com/omerfaruksoylu/consultant-management-system/commit/b151e20) password change; [6bdb92d](https://github.com/omerfaruksoylu/consultant-management-system/commit/6bdb92d) admin department view, planner calendar and leave day deletion |
| Tests | 15 → 26 tests, all pass. Two new tests failed first and found real errors (invalid month, duplicate department name); both were corrected. Each new check was removed once on purpose to confirm that its test fails. |
| Report sections updated | Abstract; 12.9 (Week 9 changes); 13 Implementation (Tables 12–13, Figures 2 and 4–6, two new challenges); 14 Testing (Table 14); Table 16 (Stage 6); 17 Results (FR-02, FR-06 and NFR-01 now Pass; new limitations and future work). |
| Consistency check | The design promises were compared with the code. NFR-03 asks for the department calendar, so the performance test now also measures it. NFR-01 asks for a test of the stored password, so T12 now checks that only a hash is stored. |
| Remaining limitations | Consultant accounts cannot be created in the application; tasks and consultants cannot be edited; no name filter in the calendar; not deployed to a server. |
| Demonstration plan | Planner assigns tasks until the weekly limit is reached and a rejected assignment shows the reason; department calendar; consultant calendar; admin switches departments and adds a planner. |
