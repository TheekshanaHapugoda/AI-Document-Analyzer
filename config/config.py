import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    DEFAULT_MODEL = "gemini-2.5-flash"
    PROMPTS_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "prompts")
