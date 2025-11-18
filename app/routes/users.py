from fastapi import APIRouter, Form, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.database import SessionLocal
from app.models.user import User
from app.utils.security import hash_password


router = APIRouter(prefix="/users", tags=["users"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/register")
def register(
    username: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db)
):
    existing_user = db.query(User).filter(User.username == username).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Please change the Username"
        )
    hashed, salt = hash_password(password)

    new_user = User(
        username=username,
        password_hash=hashed.decode(),
        salt=salt.decode()
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {"message": "Registered successfully", "username": new_user.username}