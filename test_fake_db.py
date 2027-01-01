
from concurrent.futures import ThreadPoolExecutor

import pytest

from fake_db import FakeSeatDB
from errors import SeatAlreadyTaken, SeatNotFound



# A free seat can be claimed, and the buyer becomes its owner
def test_claim_free_seat():
    db = FakeSeatDB(["A1"])
    db.claim("A1", "alice")
    assert db.owner("A1") == "alice"


# Seat is already claimed
def test_seat_already_claimed():
    db = FakeSeatDB(["A1"])
    db.claim("A1", "Bob")
    assert db.owner("A1") == "Bob"
    with pytest.raises(SeatAlreadyTaken):
        db.claim("A1","Carol")


# Seat does not exists
def test_claim_missing_seat():
    db = FakeSeatDB(["A1"])
    with pytest.raises(SeatNotFound):
        db.claim("X99","Alex")
    

# 100 buyers race for one seat: exactly one should win
def test_many_buyers_only_one_winner():
    db = FakeSeatDB(["A1"])

    def try_claim(n):
        try:
            db.claim("A1", f"buyer-{n}")
            return True
        except SeatAlreadyTaken:
            return False

    with ThreadPoolExecutor(max_workers=20) as pool:
        results = list(pool.map(try_claim, range(100)))

    assert results.count(True) == 1
    