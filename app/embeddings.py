# app/embeddings.py

import os
from langchain_openai import AzureOpenAIEmbeddings


def get_embeddings():
    """
    Returns an Azure OpenAI embeddings client.
    """

    return AzureOpenAIEmbeddings(
        azure_endpoint=os.environ["AZURE_OPENAI_ENDPOINT"],
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
        api_version=os.environ["AZURE_OPENAI_API_VERSION"],
        deployment=os.environ["AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT"],  # ✅ ONLY THIS
    )