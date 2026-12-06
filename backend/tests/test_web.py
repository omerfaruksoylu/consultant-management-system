"""System tests: real HTTP requests to the application, as a browser would send them.
Demo data: IT department with Ayse Demo (id 1, works Mon-Wed, on leave 2026-11-18),
HR department with Mehmet Demo (id 2). Users: admin, planner_it, planner_hr, ayse."""
from sqlalchemy import func, select

from app.database import Department, LeaveDay, SessionLocal, Task, User


def login(client, username, password="test-pass"):
    return client.post("/login", data={"username": username, "password": password})


def assign(client, consultant_id, day, title="Report review"):
    return client.post("/tasks", data={"consultant_id": consultant_id, "day": day, "title": title})


def count(model):
    with SessionLocal() as db:
        return db.scalar(select(func.count()).select_from(model))


def test_T01_wrong_password_is_rejected(client):                       # FR-01
    page = login(client, "planner_it", "wrong")
    assert "Wrong username or password." in page.text
    assert client.get("/", follow_redirects=False).headers["location"] == "/login"


def test_T02_consultant_cannot_use_planner_pages(client):              # FR-01
    login(client, "ayse")
    assert client.get("/", follow_redirects=False).headers["location"] == "/my-tasks"
    assign(client, 1, "2026-11-16")
    assert count(Task) == 0


def test_T03_planner_cannot_assign_to_other_department(client):        # NFR-02
    login(client, "planner_hr")
    page = assign(client, 1, "2026-11-16")                              # Ayse belongs to IT
    assert "Consultant not found in your department." in page.text
    assert count(Task) == 0


def test_T04_allowed_assignment_is_saved(client):                      # FR-05
    login(client, "planner_it")
    assert "Task assigned to Ayse Demo on 2026-11-16." in assign(client, 1, "2026-11-16").text
    assert count(Task) == 1


def test_T05_leave_day_is_rejected(client):                            # FR-05, US-01
    login(client, "planner_it")
    assert "Consultant is on leave on 2026-11-18" in assign(client, 1, "2026-11-18").text
    assert count(Task) == 0


def test_T06_same_leave_day_cannot_be_added_twice(client):             # FR-04
    login(client, "planner_it")
    client.post("/leave-days", data={"consultant_id": 1, "day": "2026-11-23"})
    page = client.post("/leave-days", data={"consultant_id": 1, "day": "2026-11-23"})
    assert "already a leave day" in page.text
    assert count(LeaveDay) == 2                                         # the demo leave day + one new


def test_T07_consultant_sees_only_own_tasks(client):                   # FR-06, US-03
    login(client, "planner_it")
    assign(client, 1, "2026-11-16", "Ayse task")
    client.get("/logout")
    login(client, "planner_hr")
    assign(client, 2, "2026-11-16", "Mehmet task")
    client.get("/logout")
    login(client, "ayse")
    page = client.get("/my-tasks?month=2026-11").text                  # calendar of November 2026
    assert "Ayse task" in page
    assert "Mehmet task" not in page


def test_T08_deleted_task_frees_the_day(client):                       # FR-05: correcting a mistake
    login(client, "planner_it")
    assign(client, 1, "2026-11-16")
    assign(client, 1, "2026-11-17")                                     # weekly limit (2) reached
    with SessionLocal() as db:
        task_id = db.scalars(select(Task.id)).first()
    assert "deleted" in client.post(f"/tasks/{task_id}/delete").text
    assert count(Task) == 1
    assert "Task assigned" in assign(client, 1, "2026-11-16").text     # the day can be used again


def test_T09_planner_cannot_delete_other_department_task(client):      # NFR-02
    login(client, "planner_it")
    assign(client, 1, "2026-11-16")
    client.get("/logout")
    login(client, "planner_hr")
    with SessionLocal() as db:
        task_id = db.scalars(select(Task.id)).first()
    assert "Task not found in your department." in client.post(f"/tasks/{task_id}/delete").text
    assert count(Task) == 1


def test_T10_calendar_navigation_and_invalid_month(client):            # FR-06
    login(client, "ayse")
    page = client.get("/my-tasks?month=2026-12").text
    assert "month=2026-11" in page and "month=2027-01" in page         # previous / next across the year end
    assert client.get("/my-tasks?month=abc").status_code == 200        # an invalid month must not crash the page


def test_T11_capacity_table_shows_used_days(client):                   # FR-05: capacity is visible before assigning
    login(client, "planner_it")
    page = assign(client, 1, "2026-11-16").text                         # Monday
    assert "Week of 16 Nov" in page and "1 / 2 days" in page and "1 / 6 days" in page
    page = assign(client, 1, "2026-11-17").text                         # Tuesday: weekly limit now reached
    assert '<td class="full">2 / 2 days</td>' in page


def change_password(client, current, new, confirm=None):
    data = {"current_password": current, "new_password": new, "confirm_password": confirm or new}
    return client.post("/password", data=data).text


def test_T12_user_changes_own_password(client):                        # NFR-01: each user has an own password
    login(client, "ayse")
    assert '<p class="ok">Password changed.</p>' in change_password(client, "test-pass", "ayse-new-pass")
    with SessionLocal() as db:                                                      # NFR-01: only salt + hash stored
        stored = db.scalars(select(User.password_hash).where(User.username == "ayse")).one()
    assert "ayse-new-pass" not in stored and len(stored.split("$")) == 2
    client.get("/logout")
    assert "Wrong username or password." in login(client, "ayse").text            # old password no longer works
    assert login(client, "ayse", "ayse-new-pass").url.path == "/my-tasks"           # new password works
    client.get("/logout")
    assert login(client, "planner_it").url.path == "/"                              # other users are not changed


def test_T13_invalid_password_change_is_rejected(client):              # NFR-01
    login(client, "planner_it")
    assert "Current password is wrong." in change_password(client, "wrong", "new-pass-123")
    assert "at least 8 characters" in change_password(client, "test-pass", "short")
    assert "do not match" in change_password(client, "test-pass", "new-pass-123", "new-pass-999")
    client.get("/logout")
    assert login(client, "planner_it").url.path == "/"                              # password is unchanged


def test_T14_duplicate_department_is_rejected(client):                 # FR-02
    login(client, "admin")
    page = client.post("/departments", data={"name": " it "}).text      # same name, other case and spaces
    assert "Rejected: Department IT already exists." in page
    assert count(Department) == 2


def test_T15_admin_switches_between_departments(client):              # FR-02: admin sees every department
    login(client, "planner_it")
    assign(client, 1, "2026-11-16", "Ayse task")
    client.get("/logout")
    login(client, "admin")
    it_page = client.get("/departments/1").text
    assert "Ayse Demo" in it_page and "Ayse task" in it_page and "planner_it" in it_page
    hr_page = client.get("/departments/2").text
    assert "Mehmet Demo" in hr_page and "Ayse" not in hr_page            # only the selected department
    client.get("/logout")
    login(client, "planner_it")
    assert client.get("/departments/1", follow_redirects=False).headers["location"] == "/"   # admin only


def test_T16_admin_adds_planner_to_new_department(client):             # FR-02: a new department can be used
    login(client, "admin")
    client.post("/departments", data={"name": "Accounting"})
    page = client.post("/departments/3/planners", data={"username": "planner_acc", "password": "temp-pass-1"}).text
    assert "Planner planner_acc added to Accounting." in page
    client.get("/logout")
    login(client, "planner_acc", "temp-pass-1")
    client.post("/consultants", data={"name": "Can Demo", "working_weekdays": [0, 1],
                                      "weekly_limit": 2, "monthly_budget_days": 5})
    with SessionLocal() as db:
        assert db.scalars(select(Department.name).join(User, User.department_id == Department.id)
                          .where(User.username == "planner_acc")).one() == "Accounting"
    assert "Can Demo" in client.get("/consultants").text and "Ayse" not in client.get("/consultants").text


def test_T17_invalid_planner_is_rejected(client):                      # FR-02
    login(client, "admin")
    assert "Username PLANNER_IT is already used." in client.post(
        "/departments/2/planners", data={"username": "PLANNER_IT", "password": "temp-pass-1"}).text
    assert "at least 8 characters" in client.post(
        "/departments/2/planners", data={"username": "planner_hr2", "password": "short"}).text
    assert count(User) == 4                                             # only the demo users


def test_T18_planner_calendar_shows_department_only(client):           # NFR-02: department calendar
    login(client, "planner_it")
    assign(client, 1, "2026-11-16", "Ayse task")
    client.get("/logout")
    login(client, "planner_hr")
    assign(client, 2, "2026-11-16", "Mehmet task")
    page = client.get("/calendar?month=2026-11").text
    assert "Mehmet: Mehmet task" in page and "Ayse" not in page          # HR sees only HR
    client.get("/logout")
    login(client, "planner_it")
    page = client.get("/calendar?month=2026-11").text
    assert "Ayse: Ayse task" in page and "Ayse: leave" in page and "Mehmet" not in page


def test_T19_deleted_leave_day_frees_the_day(client):                  # FR-04: correcting a mistake
    login(client, "planner_hr")
    with SessionLocal() as db:
        leave_id = db.scalars(select(LeaveDay.id)).first()               # Ayse's leave day 2026-11-18 (IT)
    assert "Leave day not found in your department." in client.post(f"/leave-days/{leave_id}/delete").text
    assert count(LeaveDay) == 1
    client.get("/logout")
    login(client, "planner_it")
    assert "Leave day 2026-11-18 deleted." in client.post(f"/leave-days/{leave_id}/delete").text
    assert count(LeaveDay) == 0
    assert "Task assigned" in assign(client, 1, "2026-11-18").text      # the day can be used again
