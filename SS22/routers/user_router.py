from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from core.dependencies import get_current_user
from database import get_db
from models.user_model import UserModel

router = APIRouter(prefix="/api/users", tags=["Users"])

@router.get("/me")
def get_me(current_user: UserModel = Depends(get_current_user),):
    return {
        "id": current_user.id,
        "username": current_user.username,
    }

@router.get("")
def get_users(db: Session = Depends(get_db), current_user: UserModel = Depends(get_current_user)):
    users = db.query(UserModel).order_by(UserModel.id).all()
    return [
        {
            "id": user.id,
            "username": user.username,
        }
        for user in users
    ]