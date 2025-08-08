# Config & environment variables
import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
VECTOR_STORE_PATH = os.getenv("VECTOR_STORE_PATH", "data/vector_store/")

# Centralized upload directory
UPLOAD_DIR = os.getenv("UPLOAD_DIR", "data/uploads/")

