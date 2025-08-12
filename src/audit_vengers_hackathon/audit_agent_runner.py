import sys
from strands.agent.agent import Agent
from strands.models.bedrock import BedrockModel
from strands.tools.s3_uploader import upload_file_to_s3
from strands.tools.sop_manager import get_sop_content
from strands.tools.report_manager import update_report_s3
from strands.tools.corrective_action_tool import add_to_pq,add_to_prm

model = BedrockModel(
    model_id="arn:aws:bedrock:us-east-1:569309579616:inference-profile/us.anthropic.claude-sonnet-4-20250514-v1:0",
    region_name="us-east-1"
)

auditornator_agent = Agent(
    model=model,
    tools=[upload_file_to_s3, get_sop_content, update_report_s3, add_to_pq, add_to_prm]
)

def audit_invoker(s3_bucket, s3_key, rows):

    audit_sop = get_sop_content(s3_key)

    response = auditornator_agent(f"""
        # SOP
        {audit_sop}

        # Input
        {rows}

        # Instructions
        1. Read the input and SOP
        2. {rows} will hold the list of json objects to proces
        3. 'response' = For each of the json object, perform audit according to the {audit_sop}
        4. Use tool - "update_report_s3" to convert the audit response to excel and upload to S3 using call - update_report_s3({s3_bucket}, {s3_key}, 'response')
        
        """)

    sys.stdout.write("\n")