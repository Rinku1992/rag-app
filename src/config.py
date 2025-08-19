import os
from dotenv import load_dotenv

load_dotenv()  # reads .env if present

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
OPENAI_EMBEDDING = os.getenv("OPENAI_EMBEDDING", "text-embedding-3-small")

DATA_PATH = os.getenv("DATA_PATH", "data/policies")
DB_PATH = os.getenv("DB_PATH", "vectorstore")

if not OPENAI_API_KEY:
    raise RuntimeError("OPENAI_API_KEY is missing. Set it in .env")
