from openai import AzureOpenAI
import os

client = AzureOpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    api_version=os.environ["AZURE_OPENAI_API_VERSION"],
    azure_endpoint=os.environ["AZURE_OPENAI_ENDPOINT"],
)

EMBEDDING_DEPLOYMENT = os.environ["AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT"]

VECTOR_DB = []


def add_texts_to_index(texts: list[str]):
    response = client.embeddings.create(
        model=EMBEDDING_DEPLOYMENT,
        input=texts
    )

    for text, emb in zip(texts, response.data):
        VECTOR_DB.append(
            {
                "text": text,
                "embedding": emb.embedding
            }
        )


def get_all_texts():
    return [item["text"] for item in VECTOR_DB]