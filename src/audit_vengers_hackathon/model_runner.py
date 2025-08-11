import sys
from strands.agent.agent import Agent
from strands.models.bedrock import BedrockModel

model = BedrockModel(
    model_id="arn:aws:bedrock:us-east-1:569309579616:inference-profile/us.anthropic.claude-sonnet-4-20250514-v1:0",
    region_name="us-east-1"
)

agent = Agent(
    model=model
)

response = agent("""
What is 2x2 ?
""")

sys.stdout.write("\n")
