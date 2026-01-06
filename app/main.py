from fastapi import FastAPI
from app.core.database import Base, engine
from app.api.routes.auth import router as auth_router
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pathlib import Path

from app.api.routes.post import router as post_router
from app.api.routes.follow import router as follow_router
from app.api.routes.feed import router as feed_router
from app.api.routes.like import router as like_router
from app.api.routes.notification import router as notification_router
from app.api.routes.comment import router as comment_router
from app.api.routes.search import router as search_router
from app.api.routes.stats import router as stats_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="FastAPI Clean Auth")

# ===============================
# CORS
# ===============================
origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "http://localhost:8000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ===============================
# STATIC FILES (UPLOADS)
# ===============================
# ===============================
# STATIC FILES (UPLOADS)
# ===============================
BASE_DIR = Path(__file__).resolve().parent
UPLOADS_DIR = BASE_DIR / "uploads"

UPLOADS_DIR.mkdir(parents=True, exist_ok=True)

app.mount(
    "/uploads",
    StaticFiles(directory=UPLOADS_DIR),
    name="uploads",
)

# ===============================
# ROUTERS
# ===============================
app.include_router(auth_router)
app.include_router(post_router)
app.include_router(follow_router)
app.include_router(feed_router)
app.include_router(like_router)
app.include_router(notification_router)
app.include_router(comment_router)
app.include_router(search_router)
app.include_router(stats_router)

@app.get("/")
def root():
    return {"message": "Auth API running"}
