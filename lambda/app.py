import json
import boto3

s3 = boto3.client('s3')

def handler(event, context):
    data = {"message": "Hello from real Lambda"}

    s3.put_object(
        Bucket="my-observability-bucket-12345",  # same bucket name
        Key="output.json",
        Body=json.dumps(data)
    )

    print("Uploaded to S3")

    return {
        "statusCode": 200,
        "body": json.dumps("Success")
    }