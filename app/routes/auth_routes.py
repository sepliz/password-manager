from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.user import get_user_by_username
from app.security.hashing import verify_password
from app.security.jwt_tools import create_access_token
from pydantic import BaseModel

router = APIRouter(prefix="/auth")

class LoginData(Basemodel):
    username: str
    password: str

@router.post("/login")
def login(data: LoginData, db: Sesssion = Depends(get_db)):
    user = get_user_by_name(db,data.username)

    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_access_token({"user_id": user.id})

    return {"access_token": token, "token_type": "bearer"}