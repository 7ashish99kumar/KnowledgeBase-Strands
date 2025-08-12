from strands import Agent, tool
from strands.models import BedrockModel
import sys
import boto3
import csv
import io
import json
import os

@tool
def update_report_s3(bucket_name, s3_key, records):
    s3_client = boto3.client('s3')
    file_name = os.path.basename(s3_key)

    # Convert records to CSV
    try:
        output = io.StringIO()
        if records:
            # Parse JSON string if needed
            if isinstance(records, str):
                records = json.loads(records)

            print(records[0])
            fieldnames = records[0].keys()
            writer = csv.DictWriter(output, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(records)

            audit_path = "output"
            key = f"{audit_path}/{file_name}"
            print(key)

            # Upload to S3
            s3_client.put_object(
                Bucket=bucket_name,
                Key=key,
                Body=output.getvalue(),
                ContentType='text/csv'
            )

            print(f"Uploaded {len(records)} records to s3://{bucket_name}/{key}")
            return f"Successfully uploaded audit report to s3://{bucket_name}/{key}"
        else:
            return "No records to upload"
    except Exception as e:
        print(f"Error uploading to S3: {str(e)}")
        return f"Failed to upload audit report: {str(e)}"