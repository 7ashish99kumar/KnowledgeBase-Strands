import boto3
import csv
import json
from typing import List, Dict
from strands.tools.decorator import tool

@tool
def get_file_by_s3_key(s3_bucket: str, s3_key: str) -> List[Dict[str, str]]:
    """Fetch CSV from S3 and return list of rows as JSON-like dicts"""
    try:
        s3 = boto3.client('s3')
        content = s3.get_object(Bucket=s3_bucket, Key=s3_key)['Body'].read().decode('utf-8')

        reader = csv.DictReader(content.splitlines())  # Uses first row as header
        rows = [dict(row) for row in reader]  # Convert to list of dicts

        return rows  # JSON-serializable
    except Exception as e:
        return {"error": f"Error fetching file from S3 key '{s3_key}': {e}"}
