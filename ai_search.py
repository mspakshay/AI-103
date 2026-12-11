import os
from dotenv import load_dotenv
from azure.identity import DefaultAzureCredential
from azure.search.documents import SearchClient

load_dotenv()

RAG_AI_SEARCH_ENDPOINT=os.getenv("RAG_AI_SEARCH_ENDPOINT")
RAG_AI_SEARCH_INDEXNAME=os.getenv("RAG_AI_SEARCH_INDEXNAME")

search_client = SearchClient(
    endpoint=RAG_AI_SEARCH_ENDPOINT,
    index_name=RAG_AI_SEARCH_INDEXNAME,
    credential=DefaultAzureCredential(),
)

results = search_client.search(
    search_text="refund",
    select=["chunk", "title"],
)

for result in results:
    print(f"Score:  {result['@search.score']:.4f}")
    print(f"Source: {result['title']}")
    print(f"Text:   {result['chunk']}")
    print("---")