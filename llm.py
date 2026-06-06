from google import genai
from dotenv import load_dotenv
load_dotenv()
import os

llm=genai.Client(
    api_key=os.getenv("google_api_key")
)
