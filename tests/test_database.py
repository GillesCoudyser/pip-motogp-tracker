import sqlite3

import pytest

from database import MotoGPTracker, RiderNotFoundError


@pytest.fixture
def tracker():
    motogp = MotoGPTracker(sqlite3.connect(":memory:"))
    yield motogp
    motogp.close()


def test_add_and_get_rider(tracker):
    rider = tracker.add_rider("Marco Bezzecchi", "Aprilia")
    found = tracker.get_rider(rider.id)
    assert found.name == "Marco Bezzecchi"
    assert found.team == "Aprilia"


def test_unknown_rider(tracker):
    with pytest.raises(RiderNotFoundError):
        tracker.get_rider(99)


def test_find_riders_by_id(tracker):
    first = tracker.add_rider("Marco Bezzecchi", "Aprilia")
    second = tracker.add_rider("Fabio Quartararo", "Honda")
    assert tracker.get_rider(first.id) == first
    assert tracker.get_rider(second.id) == second
