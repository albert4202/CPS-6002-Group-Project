"""Shared test fixtures.

pytest runs these automatically and passes the result to any test that
names the fixture as a parameter (for example `def test_x(client):`).
"""

import pytest

from app import create_app
from app.extensions import db
from app.models import Booking, Equipment, User
from config import TestConfig

# Password for the test users below. It only exists inside the temporary
# in-memory test database, so it is not a real credential.
TEST_PASSWORD = "test-password-123"


@pytest.fixture
def app():
    """A fresh app with an empty in-memory database for each test."""
    app = create_app(TestConfig)
    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()
        db.engine.dispose()  # close the in-memory database connection


@pytest.fixture
def client(app):
    """A fake browser that sends requests to the app without starting a server."""
    return app.test_client()


@pytest.fixture
def users(app):
    """One user for each role, all with TEST_PASSWORD.

    Use as users["admin"], users["technician"] or users["staff"].
    Emails are admin@test.example, technician@test.example, staff@test.example.
    """
    created = {}
    for role in ("admin", "technician", "staff"):
        user = User(name=f"Test {role.title()}", email=f"{role}@test.example", role=role)
        user.set_password(TEST_PASSWORD)
        db.session.add(user)
        created[role] = user
    db.session.commit()
    return created


@pytest.fixture
def equipment(app):
    """One piece of equipment in each status.

    Use as equipment["available"], equipment["booked"],
    equipment["under_maintenance"] or equipment["out_of_service"].
    """
    created = {}
    for number, status in enumerate(
        ("available", "booked", "under_maintenance", "out_of_service"), start=1
    ):
        item = Equipment(
            asset_tag=f"TEST-{number:03d}",
            name=f"Test equipment {number}",
            location="Test Lab",
            status=status,
        )
        db.session.add(item)
        created[status] = item
    db.session.commit()
    return created


@pytest.fixture
def make_booking(app):
    """Create a booking directly in the database (skipping the booking rules).

    Use inside a test as: make_booking(item, user, start, end)
    or make_booking(item, user, start, end, status="cancelled").
    Useful for setting up an existing booking before testing a clash.
    """

    def _make(item, user, start, end, status="active"):
        booking = Booking(equipment=item, user=user, start_time=start, end_time=end, status=status)
        db.session.add(booking)
        db.session.commit()
        return booking

    return _make


@pytest.fixture
def login(client):
    """Log the test client in. Use inside a test as: login("staff@test.example")."""

    def _login(email, password=TEST_PASSWORD):
        return client.post(
            "/login", data={"email": email, "password": password}, follow_redirects=True
        )

    return _login
