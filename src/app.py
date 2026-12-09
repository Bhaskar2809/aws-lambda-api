import json


def lambda_handler(event, context):
    path = event.get("rawPath", "/")
    params = event.get("queryStringParameters") or {}

    if path == "/health":
        body = {"status": "ok"}
    else:
        body = {"message": f"Hello, {params.get('name', 'world')}!"}

    return {
        "statusCode": 200,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps(body),
    }
