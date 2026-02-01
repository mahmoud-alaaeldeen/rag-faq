from dotenv import load_dotenv
import os

load_dotenv()

from langchain_openai import AzureOpenAIEmbeddings
from langchain_community.vectorstores import FAISS
# other imports...

embeddings = AzureOpenAIEmbeddings(
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
    deployment=os.getenv("AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT"),
)