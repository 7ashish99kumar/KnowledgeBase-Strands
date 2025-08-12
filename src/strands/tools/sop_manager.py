import boto3
import json
import os
from typing import Dict, Optional
from strands.tools.decorator import tool

class SOPManager:
    def __init__(self, s3_bucket: str, s3_key_prefix: str = "sop/"):
        self.s3 = boto3.client('s3')
        self.bucket = s3_bucket
        self.key_prefix = s3_key_prefix
        self.sop_memory: Dict[str, str] = {}
        self.local_sop_dir = os.path.join(os.getcwd(), "sop")  # ./sop folder in CWD
        os.makedirs(self.local_sop_dir, exist_ok=True)  # Ensure folder exists

    def load_sops(self) -> None:
        """Fetch all SOPs from S3 folder and store in memory"""
        try:
            paginator = self.s3.get_paginator('list_objects_v2')
            pages = paginator.paginate(Bucket=self.bucket, Prefix=self.key_prefix)

            for page in pages:
                for obj in page.get('Contents', []):
                    if not obj['Key'].endswith('/'):  # Skip folder entries
                        content = self.s3.get_object(Bucket=self.bucket, Key=obj['Key'])['Body'].read().decode()
                        self.sop_memory[obj['Key']] = content

                        # Save locally
                        filename = os.path.basename(obj['Key'])
                        local_path = os.path.join(self.local_sop_dir, filename)
                        with open(local_path, "w", encoding="utf-8") as f:
                            f.write(content)

                        print(f"Saved SOP locally: {local_path}")

            print(f"Loaded {len(self.sop_memory)} SOPs from S3")
        except Exception as e:
            print(f"Error loading SOPs: {e}")

    def get_sop_content(self, s3_key):
        base_path = os.path.join(os.getcwd(), "sop/")
        print(base_path)

        if 'RA' in s3_key:
            sop_file = base_path + 'Random-Audit-SOP.txt'
        elif 'AFM' in s3_key:
            sop_file = base_path + 'AFM-Audit-SOP.txt'
        elif 'HAQ' in s3_key:
            sop_file = base_path + 'HAQ-Audit-SOP.txt'
        else:
            return "No matching SOP found for the given S3 key"

        try:
            with open(sop_file, 'r') as f:
                return f.read()
        except FileNotFoundError:
            return f"SOP file not found: {sop_file}"
        except Exception as e:
            return f"Error reading SOP file: {str(e)}"

@tool
def load_sop() -> str:
    """Fetch all SOPs from S3 and store them locally"""
    sop_manager.load_sops()
    return f"Loaded {len(sop_manager.sop_memory)} SOPs from S3 and saved locally at {sop_manager.local_sop_dir}"

@tool
def get_sop_content(s3_key):
    """Tool function to fetch SOP by S3 key"""
    return sop_manager.get_sop_content(s3_key)

# Global instance
sop_manager = SOPManager("audit-vengers-bucket-hackathon-2025")