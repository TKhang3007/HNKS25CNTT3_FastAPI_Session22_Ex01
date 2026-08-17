from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
from schemas.auth_schema import LoginRequest, RegisterRequest, RegisterResponse, TokenResponse
from services.auth_service import login_user, register_user

router = APIRouter(prefix="/api", tags=["Authentication"])

@router.post("/register",response_model=RegisterResponse,status_code=status.HTTP_201_CREATED,)
def register(data: RegisterRequest, db: Session = Depends(get_db)):
    if not data.username.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username cannot be empty",
        )

    user = register_user(db, data.username, data.password,)

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username already exists",
        )

    return {
        "message": "Register successfully",
        "user": {
            "id": user.id,
            "username": user.username,
        },
    }

@router.post("/login", response_model=TokenResponse,)
def login(data: LoginRequest, db: Session = Depends(get_db)):
    token = login_user(db, data.username, data.password,)

    if token is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    return {
        "access_token": token,
        "token_type": "bearer",
    }