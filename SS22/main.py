from fastapi import FastAPI
from database import Base, engine
from models.user_model import UserModel
from routers.auth_router import router as auth_router
from routers.profile_router import router as profile_router
from routers.user_router import router as user_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="DevConnect Authentication API",
    description="Authentication with MySQL, Bcrypt and JWT",
    version="1.0.0",
)

app.include_router(auth_router)
app.include_router(profile_router)
app.include_router(user_router)

@app.get("/", tags=["System"])
def root():
    return {
        "message": "DevConnect Authentication API is running"
    }

@app.get("/health", tags=["System"])
def health():
    return {
        "status": "ok"
    }