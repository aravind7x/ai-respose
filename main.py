from dotenv import load_dotenv
from pydantic import BaseModel
import google.generativeai as genai
import os

load_dotenv()

genai.configure(api_key=os.getenv("api_key"))

model = genai.GenerativeModel("gemini-2.0-flash")

response = model.generate_content(
    "What's the weather in Vijayawada?")
