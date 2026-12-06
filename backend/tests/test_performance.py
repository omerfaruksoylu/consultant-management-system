"""NFR-03: the planner page and the department calendar with 50 consultants and one month of tasks load within 2 seconds."""
import time
from datetime import date, timedelta

from app.database import Consultant, SessionLocal, Task


def test_P01_department_page_with_50_consultants_loads_within_2_seconds(client):
    with SessionLocal() as db:
        for i in range(50):
            db.add(Consultant(id=100 + i, name=f"Consultant {i}", department_id=1, working_weekdays="0,1,2,3,4",
                              weekly_limit=5, monthly_budget_days=22))
        for i in range(50):                                    # every working day of November 2026
            for d in range(30):
                day = date(2026, 11, 1) + timedelta(days=d)
                if day.weekday() < 5:
                    db.add(Task(consultant_id=100 + i, day=day, title=f"Task {i}-{d}"))
        db.commit()
    client.post("/login", data={"username": "planner_it", "password": "test-pass"})

    for address in ["/", "/calendar?month=2026-11"]:            # planner page with capacity table; calendar
        start = time.perf_counter()
        page = client.get(address)
        seconds = time.perf_counter() - start
        print(f"\nNFR-03: {address} with 51 consultants and 1,050 tasks loaded in {seconds:.3f} s")
        assert page.status_code == 200
        assert seconds < 2.0
