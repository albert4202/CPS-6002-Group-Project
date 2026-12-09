"""Smoke tests: the main pages open, TC-SM-01 to TC-SM-04."""

import pytest


def test_tc_sm_01_login_page_opens(client):
    assert client.get("/login").status_code == 200


@pytest.mark.parametrize(
    "page",
    [
        pytest.param("/status/", id="TC-SM-02"),
        pytest.param("/bookings/", id="TC-SM-03"),
        pytest.param("/bookings/new", id="TC-SM-04"),
    ],
)
def test_main_pages_open_when_logged_in(client, users, equipment, login, page):
    login("staff@test.example")

    assert client.get(page).status_code == 200
