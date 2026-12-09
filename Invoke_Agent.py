import os
from dotenv import load_dotenv
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

# Loads variables from .env into the environment
load_dotenv()

PROJECT_ENDPOINT=os.getenv("PROJECT_ENDPOINT") #"https://atayshete-93-5752-resource.services.ai.azure.com/api/projects/atayshete-93-5752"
AGENT_NAME="Web-Search-Lab-Agent"

client=AIProjectClient(
    endpoint=PROJECT_ENDPOINT,
    credential=DefaultAzureCredential()
)

openai=client.get_openai_client()

response=openai.responses.create(
    extra_body={"agent_reference":{"name":AGENT_NAME,"type":"agent_reference"}},
    input="How to write python script to add 2 numbers?"
)

print(response.output_text)