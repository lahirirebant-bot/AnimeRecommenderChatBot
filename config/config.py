import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()
#Converting the environment variables to python variables
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
MODEL_NAME = "llama-3.1-8b-instant"
HUGGINGFACEHUB_API_TOKEN = os.getenv("HUGGINGFACEHUB_API_TOKEN")