from fastapi import APIRouter, Depends
from core.dependencies import get_current_user
from models.user_model import UserModel
from schemas.auth_schema import ProfileResponse

router = APIRouter(prefix="/api", tags=["Profile"])

@router.get("/profile", response_model=ProfileResponse,)
def profile(current_user: UserModel = Depends(get_current_user)):
    return {
        "message": f"Welcome, {current_user.username}!",
        "user": {
            "id": current_user.id,
            "username": current_user.username,
        },
    }