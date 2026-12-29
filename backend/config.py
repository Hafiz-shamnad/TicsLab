import os
import secrets

from dotenv import load_dotenv

load_dotenv()

# Without a key in .env, a new one is made at each start, which signs everyone out.
SECRET_KEY = os.getenv("JWT_SECRET_KEY") or secrets.token_hex(32)
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "60"))
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./ticslab.db")
STORAGE_DIR = os.getenv("STORAGE_DIR", "storage")
CORS_ORIGINS = os.getenv("CORS_ORIGINS", "http://localhost:3000").split(",")
