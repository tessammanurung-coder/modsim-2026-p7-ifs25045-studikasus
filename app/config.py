import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    APP_PORT = os.getenv("APP_PORT", 5000)
    BASE_URL = os.getenv("LLM_BASE_URL", "https://delcom.org/api")
    LLM_TOKEN = os.getenv("LLM_TOKEN", "TOKEN_ANDA_DISINI")
    SQLALCHEMY_DATABASE_URI = "sqlite:///db/data.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
