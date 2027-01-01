from concurrent.futures import ThreadPoolExecutor

from fake_db import SeatAlreadyTaken
from seats import claim_seat

SEAT_ID = "A1"


def try_claim(n):
    try:
        claim_seat(SEAT_ID, f"buyer-{n}")
        return True
    except SeatAlreadyTaken:
        return False


with ThreadPoolExecutor(max_workers=20) as pool:
    results = list(pool.map(try_claim, range(100)))

print(f"{results.count(True)} winner out of {len(results)} buyers")
