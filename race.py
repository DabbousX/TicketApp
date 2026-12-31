import threading
import time

seats = {"A1": None}

winners = []

lock = threading.Lock()

def buy(buyer):

    for seat in seats:
        with lock:
            if seats[seat] is None:
                time.sleep(0.01)
                seats[seat] = buyer
                winners.append(buyer)
            else:
                print("Seat not available")

# Creating 10 buyers who try to claim seat at the same time
threads = [threading.Thread(target=buy, args=(f"buyer-{n}",)) for n in range(10)]

for t in threads:
    t.start()

for t in threads:
    t.join()


print(f"Seat was bought by {len(winners)}")
print(f"buyers : {winners}")
print(seats)