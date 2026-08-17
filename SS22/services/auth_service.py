from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from core.security import create_access_token, hash_password, verify_password
from models.user_model import UserModel

def register_user(db: Session, username: str, password: str) -> UserModel | None:
    username = username.strip()

    existing_user = (db.query(UserModel).filter(UserModel.username == username).first())

    if existing_user:
        return None

    user = UserModel(
        username=username,
        hashed_password=hash_password(password),
    )
    try:
        db.add(user)
        db.commit()
        db.refresh(user)
        return user
    except IntegrityError:
        db.rollback()
        return None

def authenticate_user(db: Session, username: str, password: str,) -> UserModel | None:
    user = (db.query(UserModel).filter(UserModel.username == username.strip()).first())

    if user is None:
        return None

    if not verify_password(password, user.hashed_password):
        return None

    return user

def login_user(db: Session, username: str, password: str,) -> str | None:
    user = authenticate_user(db, username, password)

    if user is None:
        return None

    return create_access_token(user.username)