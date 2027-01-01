# Ticket App

This is a small backend that lets buyers claim seats, and an accompanying demonstration that with 100 users attempting to claim the same seat only one buyer will be able to claim it.

## The problem

If two or more users try to claim the same ticket/seat at the same time without proper handling, both would get it causing 'double booking' which is undesirable.

## How it works

in seats.py inside the 'claim_seat' function the table.update_item(...) sends one request to DynamoDB with both check and write as one step.

## Results

What happened when 100 buyers raced for one seat on the real table?

I have ran the test 5 times, every time only 1 user was able to claim the seat and was added to the seats DB


## What's in this repo

- `race.py`: 10 Threads try to claim one seat, threading.lock around the check and write only allows one to succeed. Remove 'with lock:' line 
             results in all 10 buyers getting the seat

- `fake_db.py`: Creating Fake Database with threading.lock() for race condition protection

- `test_fake_db.py`: test cases for fake_db functionality

- `stampede.py`: Testing race condition protection against Fake DB

- `seats.py`: the real 'claim_seat': a conditional write to DynamoDB that raises SeatAlreadyTaken or SeatNotFound

- `seed.py`: Resets all seats

- `stampede_real.py`: Testing race condition protection against DynamoDB with 100 buyers

## Running it

Tests (no AWS needed, they use an in-memory fake):

    python3.13 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    pytest

Demo against real DynamoDB. This needs AWS credentials (`aws configure`)
and a table named `seats` with a string key `seat_id`. Create it once with:

    aws dynamodb create-table --table-name seats \
      --attribute-definitions AttributeName=seat_id,AttributeType=S \
      --key-schema AttributeName=seat_id,KeyType=HASH \
      --billing-mode PAY_PER_REQUEST --region us-east-1

Then run:

    python3.13 seed.py            # resets all 50 seats to free
    python3.13 stampede_real.py   # 100 buyers race for seat A1

