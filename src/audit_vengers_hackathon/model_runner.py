import sys
from strands.agent.agent import Agent
from strands.models.bedrock import BedrockModel
from strands.tools.s3_uploader import upload_file_to_s3

model = BedrockModel(
    model_id="arn:aws:bedrock:us-east-1:569309579616:inference-profile/us.anthropic.claude-sonnet-4-20250514-v1:0",
    region_name="us-east-1"
)

agent = Agent(
    model=model,
    tools=[upload_file_to_s3]
)

response = agent("""

Upload file in path '/Users/ashishxo/Downloads/Kobo.xlsx' to S3 Bucket using tool - upload_file_to_s3
The call will be upload_file_to_s3('/Users/ashishxo/Downloads/Kobo.xlsx', `audit-vengers-bucket-hackathon-2025`, "test-upload")

""")

sys.stdout.write("\n")
