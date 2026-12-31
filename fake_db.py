import threading
import time


class SeatAlreadyTaken(Exception):
    pass

class SeatNotFound(Exception):
    pass

class FakeSeatDB:
    def __init__(self, seat_ids):
        self._seats = {seat_ids: None for seat_ids in seat_ids}
        self._lock = threading.Lock()


    def claim(self, seat_id, buyer_id):
        with self._lock:
            if seat_id not in self._seats:
                raise SeatNotFound(seat_id)
            if self._seats[seat_id] is not None:
                raise SeatAlreadyTaken(seat_id)
            time.sleep(0.01)
            self._seats[seat_id] = buyer_id


    def owner(self, seat_id):
        return self._seats[seat_id]