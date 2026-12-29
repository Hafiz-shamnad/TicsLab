from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from slowapi import _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded

from auth.routes import router as auth_router
from config import CORS_ORIGINS
from database import Base, engine
from rate_limit import limiter
from repos.files_routes import router as files_router
from repos.routes import router as repo_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="TicsLab")
app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

app.include_router(auth_router)
app.include_router(repo_router, prefix="/api/repos")
app.include_router(files_router, prefix="/api")
