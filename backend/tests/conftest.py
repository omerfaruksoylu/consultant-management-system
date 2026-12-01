"""Shared test set-up. pytest loads this file automatically before the tests."""
import os

# Test settings must be set before the app is imported. The tests use their own database file,
# so the development database (cms.db) is never changed. load_dotenv() does not override these values.
os.environ["CMS_DATABASE_URL"] = "sqlite:///cms_test.db"
os.environ["CMS_SECRET_KEY"] = "test-secret-key"
os.environ["CMS_DEMO_PASSWORD"] = "test-pass"

import pytest
from fastapi.testclient import TestClient

from app.database import Base, engine
from app.main import add_demo_data, app


@pytest.fixture
def client():
    """A browser-like client and a fresh database with the demo data for every test."""
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    add_demo_data()
    return TestClient(app)
