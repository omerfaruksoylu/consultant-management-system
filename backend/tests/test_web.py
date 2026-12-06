"""System tests: real HTTP requests to the application, as a browser would send them.
Demo data: IT department with Ayse Demo (id 1, works Mon-Wed, on leave 2026-11-18),
HR department with Mehmet Demo (id 2). Users: admin, planner_it, planner_hr, ayse."""
from sqlalchemy import func, select

from app.database import LeaveDay, SessionLocal, Task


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
