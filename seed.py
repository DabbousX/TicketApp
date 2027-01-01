import boto3

table = boto3.resource("dynamodb").Table("seats")
with table.batch_writer() as batch:
    for row in "ABCDE":
        for number in range(1,11):
            batch.put_item(Item={"seat_id": f"{row}{number}"})
print("Reset: 50 free seats")