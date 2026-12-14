import json

def lambda_handler(event, context):
    # Handles both direct test events and SQS messages
    if "Records" in event:
        for record in event["Records"]:
            print(f"Processing message: {record['body']}")
        return {"status": "done"}

    name = event.get("name", "friend")
    print(f"Received event: {json.dumps(event)}")
    return {
        "statusCode": 200,
        "body": f"Hello, {name}, from Lambda!"
    }