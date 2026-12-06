import calendar
import os
from datetime import date, timedelta
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI, Form, Request
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy import func, select
from starlette.middleware.sessions import SessionMiddleware

from app import constraints
from app.database import Consultant, Department, LeaveDay, SessionLocal, Task, User
from app.security import hash_password, verify_password

load_dotenv()                                   # read settings from backend/.env (not in Git)
if not os.environ.get("CMS_SECRET_KEY") or not os.environ.get("CMS_DEMO_PASSWORD"):
    raise RuntimeError("Missing settings: copy .env.example to .env and fill in the values.")

app = FastAPI(title="Consultant Management System")
app.add_middleware(SessionMiddleware, secret_key=os.environ["CMS_SECRET_KEY"])   # signs the login cookie
templates = Jinja2Templates(directory=Path(__file__).parent / "templates")
app.mount("/static", StaticFiles(directory=Path(__file__).parent / "static"), name="static")   # CSS file
WEEKDAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
templates.env.filters["weekdays"] = lambda text: ", ".join(WEEKDAYS[int(d)] for d in text.split(","))   # "0,3" -> "Mon, Thu"


def add_demo_data():
    """Add invented demo data the first time the app starts. All demo users get CMS_DEMO_PASSWORD from .env."""
    with SessionLocal() as db:
        if db.scalars(select(Department)).first():
            return
        password = os.environ["CMS_DEMO_PASSWORD"]
        db.add_all([Department(id=1, name="IT"), Department(id=2, name="HR")])
        db.add(Consultant(id=1, name="Ayse Demo", department_id=1, working_weekdays="0,1,2",
                          weekly_limit=2, monthly_budget_days=6))
        db.add(Consultant(id=2, name="Mehmet Demo", department_id=2, working_weekdays="0,1,2,3,4",
                          weekly_limit=3, monthly_budget_days=10))
        db.add(LeaveDay(consultant_id=1, day=date(2026, 11, 18)))
        db.add_all([
            User(username="admin", role="admin", password_hash=hash_password(password)),
            User(username="planner_it", role="planner", department_id=1, password_hash=hash_password(password)),
            User(username="planner_hr", role="planner", department_id=2, password_hash=hash_password(password)),
            User(username="ayse", role="consultant", consultant_id=1, password_hash=hash_password(password)),
        ])
        db.commit()
        print("Demo users created: admin, planner_it, planner_hr, ayse (password: CMS_DEMO_PASSWORD in .env)")


add_demo_data()


# ---------- Login and roles (FR-01) ----------

HOME_PAGE = {"admin": "/departments", "planner": "/", "consultant": "/my-tasks"}


def get_user(request: Request, db, role: str | None = None):
    """Return the logged-in user if they have the given role (any role if None), otherwise None."""
    user_id = request.session.get("user_id")
    user = db.get(User, user_id) if user_id else None
    return user if user and (role is None or user.role == role) else None


def go_home(request: Request, db):
    """Send a user who may not open this page to their own home page, or to the login page."""
    user_id = request.session.get("user_id")
    user = db.get(User, user_id) if user_id else None
    return RedirectResponse(HOME_PAGE[user.role] if user else "/login", status_code=303)


def render(request: Request, page: str, user, **data):
    return templates.TemplateResponse(request, page, {"user": user, **data})


@app.get("/login")
def login_page(request: Request):
    return render(request, "login.html", None)


@app.post("/login")
def login(request: Request, username: str = Form(), password: str = Form()):
    with SessionLocal() as db:
        user = db.scalars(select(User).where(User.username == username)).first()
        if not user or not verify_password(password, user.password_hash):
            return render(request, "login.html", None, message="Wrong username or password.", ok=False)
        request.session["user_id"] = user.id
        return RedirectResponse(HOME_PAGE[user.role], status_code=303)


@app.get("/logout")
def logout(request: Request):
    request.session.clear()
    return RedirectResponse("/login", status_code=303)


# ---------- Every user: change own password (NFR-01) ----------

@app.get("/password")
def password_page(request: Request):
    with SessionLocal() as db:
        user = get_user(request, db)
        if not user:
            return go_home(request, db)
        return render(request, "password.html", user)


@app.post("/password")
def change_password(request: Request, current_password: str = Form(), new_password: str = Form(),
                    confirm_password: str = Form()):
    with SessionLocal() as db:
        user = get_user(request, db)
        if not user:
            return go_home(request, db)
        error = None
        if not verify_password(current_password, user.password_hash):
            error = "Current password is wrong."
        elif len(new_password) < 8:
            error = "New password must be at least 8 characters."
        elif new_password != confirm_password:
            error = "New passwords do not match."
        elif new_password == current_password:
            error = "New password must be different from the current one."
        if error:
            return render(request, "password.html", user, message=f"Rejected: {error}", ok=False)
        user.password_hash = hash_password(new_password)          # stored only as salt + hash
        db.commit()
        return render(request, "password.html", user, message="Password changed.", ok=True)


# ---------- Admin: departments (FR-02) ----------

def show_departments(request: Request, db, user, message=None, ok=True):
    departments = db.scalars(select(Department).order_by(Department.name)).all()
    consultants = {d.id: len(consultants_of(db, d.id)) for d in departments}
    planners = {d.id: db.scalars(select(User.username).where(User.role == "planner", User.department_id == d.id)).all()
                for d in departments}
    return render(request, "departments.html", user, message=message, ok=ok,
                  departments=departments, consultants=consultants, planners=planners)


@app.get("/departments")
def departments_page(request: Request):
    with SessionLocal() as db:
        user = get_user(request, db, "admin")
        if not user:
            return go_home(request, db)
        return show_departments(request, db, user)


@app.post("/departments")
def add_department(request: Request, name: str = Form()):
    with SessionLocal() as db:
        user = get_user(request, db, "admin")
        if not user:
            return go_home(request, db)
        if not name.strip():
            return show_departments(request, db, user, "Rejected: Name cannot be empty.", ok=False)
        same = db.scalars(select(Department).where(func.lower(Department.name) == name.strip().lower())).first()
        if same:                                                   # the name is unique in the database
            return show_departments(request, db, user, f"Rejected: Department {same.name} already exists.", ok=False)
        db.add(Department(name=name.strip()))
        db.commit()
        return show_departments(request, db, user, f"Department {name.strip()} added.")


def show_department(request: Request, db, user, department, message=None, ok=True):
    """One department for the admin: switch tabs, capacity, tasks, leave days and planners (read-only)."""
    consultants = consultants_of(db, department.id)
    ids = [c.id for c in consultants]
    tasks = db.scalars(select(Task).where(Task.consultant_id.in_(ids)).order_by(Task.day)).all()
    leave_days = db.scalars(select(LeaveDay).where(LeaveDay.consultant_id.in_(ids)).order_by(LeaveDay.day)).all()
    planners = db.scalars(select(User).where(User.role == "planner", User.department_id == department.id)).all()
    today = date.today()
    return render(request, "department.html", user, message=message, ok=ok, department=department,
                  departments=db.scalars(select(Department).order_by(Department.name)).all(),
                  consultants=consultants, used=capacity(db, consultants, today), week=constraints.week_start(today),
                  month=today, tasks=tasks, leave_days=leave_days, planners=planners,
                  names={c.id: c.name for c in consultants})


@app.get("/departments/{department_id}")
def department_page(request: Request, department_id: int):
    with SessionLocal() as db:
        user = get_user(request, db, "admin")
        if not user:
            return go_home(request, db)
        department = db.get(Department, department_id)
        if not department:
            return show_departments(request, db, user, "Rejected: Department not found.", ok=False)
        return show_department(request, db, user, department)


@app.post("/departments/{department_id}/planners")
def add_planner(request: Request, department_id: int, username: str = Form(), password: str = Form()):
    """The admin creates a planner with a temporary password; the planner changes it on /password."""
    with SessionLocal() as db:
        user = get_user(request, db, "admin")
        if not user:
            return go_home(request, db)
        department = db.get(Department, department_id)
        if not department:
            return show_departments(request, db, user, "Rejected: Department not found.", ok=False)
        username = username.strip()
        error = None
        if not username:
            error = "Username cannot be empty."
        elif db.scalars(select(User).where(func.lower(User.username) == username.lower())).first():
            error = f"Username {username} is already used."
        elif len(password) < 8:
            error = "Temporary password must be at least 8 characters."
        if error:
            return show_department(request, db, user, department, f"Rejected: {error}", ok=False)
        db.add(User(username=username, role="planner", department_id=department.id,
                    password_hash=hash_password(password)))
        db.commit()
        return show_department(request, db, user, department, f"Planner {username} added to {department.name}.")


# ---------- Planner: only the consultants of the planner's department (NFR-02) ----------

def consultants_of(db, department_id: int):
    return db.scalars(select(Consultant).where(Consultant.department_id == department_id)).all()


def department_consultants(db, user):
    return consultants_of(db, user.department_id)


def find_consultant(db, user, consultant_id: int):
    """Return the consultant only if they belong to the planner's department."""
    consultant = db.get(Consultant, consultant_id)
    return consultant if consultant and consultant.department_id == user.department_id else None


def check(db, consultant: Consultant, day: date) -> constraints.CheckResult:
    """Read the consultant's data from the database and run the restriction check."""
    rules = constraints.Consultant(
        id=consultant.id,
        working_weekdays={int(d) for d in consultant.working_weekdays.split(",")},
        weekly_limit=consultant.weekly_limit,
        monthly_budget_days=consultant.monthly_budget_days,
        leave_days=set(db.scalars(select(LeaveDay.day).where(LeaveDay.consultant_id == consultant.id))),
    )
    return constraints.check_assignment(rules, assignments(db, consultant.id), day)


def assignments(db, consultant_id: int) -> list[constraints.Assignment]:
    return [constraints.Assignment(consultant_id, d)
            for d in db.scalars(select(Task.day).where(Task.consultant_id == consultant_id))]


def capacity(db, consultants, day: date) -> dict:
    """Used days of each consultant in the week and the month of `day`, e.g. {1: (1, 4)}."""
    return {c.id: constraints.used_days(c.id, assignments(db, c.id), day) for c in consultants}


def show_tasks(request: Request, db, user, message=None, ok=True, day: date | None = None):
    """`day` selects the week and month of the capacity table: the assigned day, or today."""
    day = day or date.today()
    consultants = department_consultants(db, user)
    tasks = db.scalars(select(Task).join(Consultant).where(Consultant.department_id == user.department_id)
                       .order_by(Task.day)).all()
    return render(request, "index.html", user, message=message, ok=ok, consultants=consultants, tasks=tasks,
                  names={c.id: c.name for c in consultants}, used=capacity(db, consultants, day),
                  week=constraints.week_start(day), month=day)


@app.get("/")
def home(request: Request):
    with SessionLocal() as db:
        user = get_user(request, db, "planner")
        if not user:
            return go_home(request, db)
        return show_tasks(request, db, user)


@app.post("/tasks")
def assign_task(request: Request, consultant_id: int = Form(), day: date = Form(), title: str = Form()):
    with SessionLocal() as db:
        user = get_user(request, db, "planner")
        if not user:
            return go_home(request, db)
        if not title.strip():
            return show_tasks(request, db, user, "Rejected: Task title cannot be empty.", ok=False)
        consultant = find_consultant(db, user, consultant_id)
        if not consultant:
            return show_tasks(request, db, user, "Rejected: Consultant not found in your department.", ok=False)
        result = check(db, consultant, day)
        if result.allowed:
            db.add(Task(consultant_id=consultant_id, day=day, title=title))
            db.commit()
            return show_tasks(request, db, user, f"Task assigned to {consultant.name} on {day}.", day=day)
        return show_tasks(request, db, user, f"Rejected: {result.reason}.", ok=False, day=day)


@app.post("/tasks/{task_id}/delete")
def delete_task(request: Request, task_id: int):
    with SessionLocal() as db:
        user = get_user(request, db, "planner")
        if not user:
            return go_home(request, db)
        task = db.get(Task, task_id)
        if not task or not find_consultant(db, user, task.consultant_id):
            return show_tasks(request, db, user, "Rejected: Task not found in your department.", ok=False)
        day = task.day
        db.delete(task)
        db.commit()
        return show_tasks(request, db, user, f"Task on {day} deleted.", day=day)


def show_consultants(request: Request, db, user, message=None, ok=True):
    consultants = department_consultants(db, user)
    leave_days = db.scalars(select(LeaveDay).join(Consultant).where(Consultant.department_id == user.department_id)
                            .order_by(LeaveDay.day)).all()
    return render(request, "consultants.html", user, message=message, ok=ok,
                  consultants=consultants, leave_days=leave_days, names={c.id: c.name for c in consultants})


@app.get("/consultants")
def consultants_page(request: Request):
    with SessionLocal() as db:
        user = get_user(request, db, "planner")
        if not user:
            return go_home(request, db)
        return show_consultants(request, db, user)


@app.post("/consultants")
def add_consultant(request: Request, name: str = Form(), working_weekdays: list[int] = Form(default=[]),
                   weekly_limit: int = Form(), monthly_budget_days: int = Form()):
    with SessionLocal() as db:
        user = get_user(request, db, "planner")
        if not user:
            return go_home(request, db)
        if not name.strip():
            return show_consultants(request, db, user, "Rejected: Name cannot be empty.", ok=False)
        if not working_weekdays:
            return show_consultants(request, db, user, "Rejected: Select at least one working day.", ok=False)
        if weekly_limit < 1 or monthly_budget_days < 1:
            return show_consultants(request, db, user, "Rejected: Limits must be at least 1 day.", ok=False)
        db.add(Consultant(name=name.strip(), department_id=user.department_id,
                          working_weekdays=",".join(str(d) for d in sorted(working_weekdays)),
                          weekly_limit=weekly_limit, monthly_budget_days=monthly_budget_days))
        db.commit()
        return show_consultants(request, db, user, f"Consultant {name.strip()} added.")


@app.post("/leave-days")
def add_leave_day(request: Request, consultant_id: int = Form(), day: date = Form()):
    with SessionLocal() as db:
        user = get_user(request, db, "planner")
        if not user:
            return go_home(request, db)
        if not find_consultant(db, user, consultant_id):
            return show_consultants(request, db, user, "Rejected: Consultant not found in your department.", ok=False)
        if db.scalars(select(LeaveDay).where(LeaveDay.consultant_id == consultant_id, LeaveDay.day == day)).first():
            return show_consultants(request, db, user, f"Rejected: {day} is already a leave day.", ok=False)
        db.add(LeaveDay(consultant_id=consultant_id, day=day))
        db.commit()
        return show_consultants(request, db, user, f"Leave day {day} added.")


@app.post("/leave-days/{leave_id}/delete")
def delete_leave_day(request: Request, leave_id: int):
    """Remove a leave day added by mistake; the day can be used for tasks again."""
    with SessionLocal() as db:
        user = get_user(request, db, "planner")
        if not user:
            return go_home(request, db)
        leave = db.get(LeaveDay, leave_id)
        if not leave or not find_consultant(db, user, leave.consultant_id):
            return show_consultants(request, db, user, "Rejected: Leave day not found in your department.", ok=False)
        day = leave.day
        db.delete(leave)
        db.commit()
        return show_consultants(request, db, user, f"Leave day {day} deleted.")


# ---------- Calendars: consultant (own tasks) and planner (whole department) ----------

def month_view(month: str) -> dict:
    """Weeks of the month for a calendar; ?month=2026-12 selects the month, the default is the current month."""
    try:
        first = date.fromisoformat(month + "-01") if month else date.today().replace(day=1)
    except ValueError:                                     # invalid month in the address: show this month
        first = date.today().replace(day=1)
    weeks = calendar.Calendar().monthdatescalendar(first.year, first.month)    # weeks Monday-Sunday
    previous = (first - timedelta(days=1)).replace(day=1)                     # first day of last month
    following = date(first.year + first.month // 12, first.month % 12 + 1, 1)  # first day of next month
    return {"first": first, "weeks": weeks, "start": weeks[0][0], "end": weeks[-1][-1],
            "previous": previous.strftime("%Y-%m"), "following": following.strftime("%Y-%m")}


@app.get("/my-tasks")
def my_tasks(request: Request, month: str = ""):
    """FR-06: the consultant sees only their own tasks, read-only."""
    with SessionLocal() as db:
        user = get_user(request, db, "consultant")
        if not user:
            return go_home(request, db)
        view = month_view(month)
        tasks = db.scalars(select(Task).where(Task.consultant_id == user.consultant_id,
                                              Task.day >= view["start"], Task.day <= view["end"])).all()
        by_day = {}
        for t in tasks:
            by_day.setdefault(t.day, []).append({"text": t.title, "kind": "task"})
        return render(request, "my_tasks.html", user, by_day=by_day, link="/my-tasks", **view)


@app.get("/calendar")
def department_calendar(request: Request, month: str = ""):
    """The planner sees the tasks and leave days of all consultants in their own department (NFR-02)."""
    with SessionLocal() as db:
        user = get_user(request, db, "planner")
        if not user:
            return go_home(request, db)
        view = month_view(month)
        names = {c.id: c.name.split()[0] for c in department_consultants(db, user)}     # "Ayse Demo" -> "Ayse"
        tasks = db.scalars(select(Task).where(Task.consultant_id.in_(names),
                                              Task.day >= view["start"], Task.day <= view["end"])).all()
        leave_days = db.scalars(select(LeaveDay).where(LeaveDay.consultant_id.in_(names),
                                                       LeaveDay.day >= view["start"], LeaveDay.day <= view["end"])).all()
        by_day = {}
        for l in leave_days:
            by_day.setdefault(l.day, []).append({"text": f"{names[l.consultant_id]}: leave", "kind": "leave"})
        for t in tasks:
            by_day.setdefault(t.day, []).append({"text": f"{names[t.consultant_id]}: {t.title}", "kind": "task"})
        return render(request, "calendar.html", user, by_day=by_day, link="/calendar", **view)
