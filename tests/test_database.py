import sqlite3

import pytest

from motogp_tracker.database import MotoGPTracker
from motogp_tracker.models import RiderNotFoundError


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


def test_get_all_riders_in_id_order(tracker):
    marco = tracker.add_rider("Marco Bezzecchi", "Aprilia Racing")
    fabio = tracker.add_rider("Fabio Quartararo", "Yamaha")
    assert tracker.get_all_riders() == [
        (marco.id, marco.name, marco.team),
        (fabio.id, fabio.name, fabio.team)
    ]


def test_unknown_rider(tracker):
    with pytest.raises(RiderNotFoundError):
        tracker.get_rider(99)


def test_find_riders_by_id(tracker):
    first = tracker.add_rider("Marco Bezzecchi", "Aprilia")
    second = tracker.add_rider("Fabio Quartararo", "Honda")
    assert tracker.get_rider(first.id) == first
    assert tracker.get_rider(second.id) == second


def test_get_rider_by_name(tracker):
    tracker.add_rider("Marco Bezzecchi", "Aprilia Racing")
    rider = tracker.add_rider("Raúl Fernández", "Trackhouse MotoGP Team")
    assert tracker.get_rider_by_name("Raúl Fernández") == rider


def test_unknown_rider_name(tracker):
    tracker.add_rider("Marco Bezzecchi", "Aprilia Racing")
    with pytest.raises(RiderNotFoundError):
        tracker.get_rider_by_name("Unknown Rider")


def test_add_and_get_race_results(tracker):
    marco = tracker.add_rider("Marco Bezzecchi", "Aprilia")
    fabio = tracker.add_rider("Fabio Quartararo", "Honda")

    tracker.add_race_result(marco.id, "Spanish GP", 1, 25)
    tracker.add_race_result(fabio.id, "Spanish GP", 16, 0)
    tracker.add_race_result(marco.id, "Italian GP", 2, 20)

    assert tracker.get_race_results(marco.id) == [
        ("Spanish GP", 1, 25),
        ("Italian GP", 2, 20)
    ]
    assert tracker.get_race_results(fabio.id) == [("Spanish GP", 16, 0)]


def test_rider_without_race_results(tracker):
    rider = tracker.add_rider("Marco Bezzecchi", "Aprilia")
    assert tracker.get_race_results(rider.id) == []


def test_add_race_result_for_unknown_rider(tracker):
    with pytest.raises(RiderNotFoundError):
        tracker.add_race_result(99, "Spanish GP", 1, 25)


def test_get_race_results_for_unknown_rider(tracker):
    with pytest.raises(RiderNotFoundError):
        tracker.get_race_results(99)


def test_grand_prix_results_in_finishing_order(tracker):
    pedro = tracker.add_rider("Pedro Acosta", "KTM")
    marco = tracker.add_rider("Marco Bezzecchi", "Aprilia")
    tracker.add_race_result(pedro.id, "Thailand GP", 2, 20)
    tracker.add_race_result(marco.id, "Brazil GP", 1, 25)
    tracker.add_race_result(marco.id, "Thailand GP", 1, 25)

    assert tracker.get_grand_prix_results("thailand gp") == [
        ("Marco Bezzecchi", 1, 25),
        ("Pedro Acosta", 2, 20)
    ]


def test_unknown_grand_prix(tracker):
    assert tracker.get_grand_prix_results("Unknown GP") == []


def test_standings_add_points_and_sort_highest_first(tracker):
    marc = tracker.add_rider("Marc Márquez", "Ducati")
    marco = tracker.add_rider("Marco Bezzecchi", "Aprilia")
    tracker.add_race_result(marc.id, "Spanish GP", 1, 25)
    tracker.add_race_result(marco.id, "Spanish GP", 2, 20)
    tracker.add_race_result(marco.id, "Italian GP", 3, 16)

    assert tracker.get_standings() == [
        ("Marco Bezzecchi", "Aprilia", 36),
        ("Marc Márquez", "Ducati", 25)
    ]


def test_standings_sort_equal_points_by_name(tracker):
    jack = tracker.add_rider("Jack Miller", "Yamaha")
    brad = tracker.add_rider("Brad Binder", "KTM")
    tracker.add_race_result(jack.id, "Spanish GP", 16, 0)
    tracker.add_race_result(brad.id, "Spanish GP", 17, 0)

    assert tracker.get_standings() == [
        ("Brad Binder", "KTM", 0),
        ("Jack Miller", "Yamaha", 0)
    ]


def test_position_cannot_be_zero(tracker):
    rider = tracker.add_rider("Marco Bezzecchi", "Aprilia")
    with pytest.raises(sqlite3.IntegrityError):
        tracker.add_race_result(rider.id, "Spanish GP", 0, 0)


def test_points_cannot_be_negative(tracker):
    rider = tracker.add_rider("Fabio Quartararo", "Honda")
    with pytest.raises(sqlite3.IntegrityError):
        tracker.add_race_result(rider.id, "Spanish GP", 16, -1)
