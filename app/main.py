from fastapi import FastAPI
from app.core.database import Base, engine
from app.api.routes.auth import router as auth_router
from fastapi.middleware.cors import CORSMiddleware
Base.metadata.create_all(bind=engine)

app = FastAPI(title="FastAPI Clean Auth")

# Allow frontend URL
origins = [
    "http://localhost:5173",  # vite react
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
app.include_router(auth_router)

@app.get("/")
def root():
    return {"message": "Auth API running"}
