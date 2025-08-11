import os
import boto3
import mimetypes
from strands.tools.decorator import tool

@tool
def upload_file_to_s3(local_path: str, bucket: str, file_name: str) -> str:
    """
    Uploads a local file (HTML/image/any type) to a specified S3 bucket and key. Can also upload an empty file.
    """
    s3 = boto3.client("s3")
    if not os.path.isfile(local_path):
        return f"❌ File not found: {local_path}"

    content_type, _ = mimetypes.guess_type(local_path)
    audit_path = "output"
    s3_key = f"{audit_path}/{file_name}"

    with open(local_path, "rb") as f:
        s3.upload_fileobj(
            f,
            bucket,
            s3_key,
            ExtraArgs={"ContentType": content_type or "application/octet-stream"}
        )

    return f"✅ File uploaded to s3://{bucket}/{s3_key} (type: {content_type or 'unknown'})"

