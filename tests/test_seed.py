"""Setup check: the sample data loads into an empty database."""

from app.models import Equipment, User
from app.seed import seed_sample_data


def test_seed_creates_sample_data(app):
    counts = seed_sample_data("test-password")

    assert counts["users"] == 5
    assert counts["equipment"] == 10
    assert User.query.filter_by(role="admin").count() == 1
    assert Equipment.query.filter_by(asset_tag="MIC-001").one().location == "Biology Lab 2.14"
