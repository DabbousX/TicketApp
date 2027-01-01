from concurrent.futures import ThreadPoolExecutor

from errors import SeatAlreadyTaken
from fake_db import FakeSeatDB

db = FakeSeatDB(["A1", "A2"])


def try_claim(n):
    try:
        db.claim("A1", f"buyer-{n}")
        return True
    except SeatAlreadyTaken:
        return False


with ThreadPoolExecutor(max_workers=20) as pool:
    results = list(pool.map(try_claim, range(100)))

print(f"{results.count(True)} winner(s) out of {len(results)} buyers")
print(f"A1 belongs to {db.owner('A1')}")

