import boto3
from botocore.exceptions import ClientError

from fake_db import SeatAlreadyTaken, SeatNotFound


TABLE_NAME = "seats"


def get_table():
    session = boto3.session.Session()
    return session.resource("dynamodb").Table(TABLE_NAME)


def claim_seat(seat_id, buyer_id):
    table = get_table()
    try:
        table.update_item(
            Key={"seat_id": seat_id},
            UpdateExpression="SET buyer_id = :b",
            ConditionExpression="attribute_exists(seat_id) AND attribute_not_exists(buyer_id)",
            ExpressionAttributeValues={":b": buyer_id},
        )
    except ClientError as e:
        if e.response["Error"]["Code"] == "ConditionalCheckFailedException":
            seat_exists = "Item" in table.get_item(Key={"seat_id": seat_id})
            if seat_exists:
                raise SeatAlreadyTaken(seat_id)
            raise SeatNotFound(seat_id)
        raise