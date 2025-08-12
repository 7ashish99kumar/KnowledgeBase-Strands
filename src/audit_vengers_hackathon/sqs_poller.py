import boto3
import json
import time
from strands.tools.sop_manager import load_sop
from strands.tools.s3_fetcher import get_file_by_s3_key
from audit_vengers_hackathon.audit_agent_runner import audit_invoker

def poll_sqs_messages():
    sqs = boto3.client('sqs', region_name='us-east-1')
    queue_url = 'https://sqs.us-east-1.amazonaws.com/569309579616/audit-vengers-bucket-hackathon-2025'

    print("Starting SQS polling...")

    while True:
        try:
            # Poll messages from SQS
            response = sqs.receive_message(
                QueueUrl=queue_url,
                MaxNumberOfMessages=10,
                WaitTimeSeconds=20  # Long polling
            )

            messages = response.get('Messages', [])

            if messages:
                print(f"Received {len(messages)} message(s) {messages}")

                for message in messages:
                    # Parse message body
                    body = json.loads(message['Body'])
                    print(f"Event received: {body}")

                    # Process the S3 event
                    bucket = body['bucket']
                    key = body['key']
                    event_name = body['eventName']
                    event_time = body['eventTime']

                    print(f"Processing file: {key} from bucket: {bucket}")
                    print(f"Event: {event_name} at {event_time}")

                    # Your processing logic here
                    process_file(bucket, key)

                    # Delete message after processing
                    sqs.delete_message(
                        QueueUrl=queue_url,
                        ReceiptHandle=message['ReceiptHandle']
                    )
                    print("Message processed and deleted")
            else:
                print("No messages received, continuing to poll...")

        except Exception as e:
            print(f"Error polling SQS: {e}")
            sqs.delete_message(
                QueueUrl=queue_url,
                ReceiptHandle=message['ReceiptHandle']
            )
            print("Message errored and deleted")
            time.sleep(5)

def process_file(bucket, key):
    """Process the uploaded file - choose method based on key"""
    print(f"Processing file {key} from bucket {bucket}")

    if "sop" in key.lower():
        load_sop()
    elif "input" in key.lower():
        rows = get_file_by_s3_key(bucket, key)
        audit_invoker(bucket, key, rows)
    else:
        print("No matching keyword found in key. Skipping processing.")
