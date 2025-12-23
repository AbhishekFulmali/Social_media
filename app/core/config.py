from dotenv import load_dotenv
import os

load_dotenv()

class Settings:
    PROJECT_NAME = "FastAPI Auth"
    SECRET_KEY = os.getenv("SECRET_KEY", "supersecretkey")
    ALGORITHM = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES = 30
    DATABASE_URL = "sqlite:///./test.db"

settings = Settings()
