import os
from dotenv import load_dotenv


# Loads variables from .env into the environment
load_dotenv()

PROJECT_ENDPOINT=os.getenv("PROJECT_ENDPOINT")
print(PROJECT_ENDPOINT)