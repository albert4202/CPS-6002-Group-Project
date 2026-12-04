"""Shared test fixtures.

pytest runs these automatically and passes the result to any test that
names the fixture as a parameter (for example `def test_x(client):`).
"""

import pytest

from app import create_app
from app.extensions import db
from config import TestConfig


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
