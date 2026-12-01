# Week 7 Progress Log — Reproducibility, Installation and Integration

| Field | Student response |
|---|---|
| Student | Ömer Faruk Soylu |
| Project title | Consultant Management System: Constraint-Aware Scheduling for Departments Working with Consulting Firms |
| GitHub URL | https://github.com/omerfaruksoylu/consultant-management-system |
| Week 7 date | 1 December 2026 |
| Tasks planned | Check the integration; document the dependencies; write an installation guide; test the installation from a fresh clone; correct problems; update GitHub and the report. |
| Tasks completed | Dependencies moved from `requirements.txt` to Poetry (`pyproject.toml`, `poetry.lock`, test tools in a development group); README rewritten as an installation guide with a table of common problems; installation tested from a fresh clone (R01–R06), two problems corrected, retest passed; report chapter 16. |
| GitHub commits | [98ad717](https://github.com/omerfaruksoylu/consultant-management-system/commit/98ad717) build: manage dependencies with Poetry; [eb3a4da](https://github.com/omerfaruksoylu/consultant-management-system/commit/eb3a4da) fix: rename env.example to .env.example; [364c07a](https://github.com/omerfaruksoylu/consultant-management-system/commit/364c07a) docs: run Python tools with python -m to avoid Device Guard blocks |
| Reproducibility test | Windows 11, Python 3.14.7, Poetry 2.5.1, tested by myself in a new folder. First run (98ad717): R03 and R06 failed. Retest (364c07a): R01–R06 passed (report Table 29, Figures 13–14). |
| Problems encountered | 1) The example settings file was named `env.example`, so the documented copy command failed. 2) Windows Device Guard blocked the launcher `.venv\Scripts\pytest.exe`. |
| Solutions | 1) Renamed the file with `git mv`. 2) Documented the commands as `poetry run python -m pytest` and `poetry run python -m uvicorn`, and added the error to the README. |
| References consulted | Poetry documentation (basic usage). |
| Report sections updated | New chapter 16: Integration, Dependencies and Configuration (Table 28), Installation Guide, Reproducibility Test (Table 29, Figures 13–14), Problems and Corrections, Development Stage 5 (Table 30), Answers to the Week 7 questions, Limitations. |
| Next week plan | Complete all report chapters (conclusion, limitations, future work, final requirement status), final README and repository check, prepare the demonstration on 7 December. |
