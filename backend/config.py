import os 
from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(__file__), "../.env"))

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY") 
SERPAPI_KEY = os.getenv("SERPAPI_KEY") 
MONGO_URI = os.getenv("MONGO_URI") 
JWT_SECRET = os.getenv("JWT_SECRET") 
HF_API_KEY = os.getenv("HF_API_KEY") 
