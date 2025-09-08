import sys
from strands.agent.agent import Agent
from strands.models.bedrock import BedrockModel
from strands.tools.s3_uploader import upload_file_to_s3
from strands.tools.sop_manager import load_sop
from audit_vengers_hackathon.sqs_poller import poll_sqs_messages

model = BedrockModel(
    model_id="arn:aws:bedrock:us-east-1:<aws-account-id>:inference-profile/us.anthropic.claude-sonnet-<version>:0",
    region_name="us-east-1"
)

sop_reader_agent = Agent(
    model=model,
    tools=[upload_file_to_s3, load_sop]
)

response = sop_reader_agent("""
Use tool - load_sop to fetch and store the sop's locally.
""")

poll_sqs_messages()

sys.stdout.write("\n")
