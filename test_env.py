from dotenv import load_dotenv
import os

load_dotenv()

print("KEY:", os.getenv("AZURE_OPENAI_API_KEY"))
print("ENDPOINT:", os.getenv("AZURE_OPENAI_ENDPOINT"))
print("CHAT DEPLOYMENT:", os.getenv("AZURE_OPENAI_CHAT_DEPLOYMENT"))
print("EMBED DEPLOYMENT:", os.getenv("AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT"))