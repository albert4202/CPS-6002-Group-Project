"""Shared test fixtures.

pytest runs these automatically and passes the result to any test that
names the fixture as a parameter (for example `def test_x(client):`).
"""

import pytest

from app import create_app
from config import TestConfig


@pytest.fixture
def app():
    return create_app(TestConfig)


@pytest.fixture
def client(app):
    """A fake browser that sends requests to the app without starting a server."""
    return app.test_client()
