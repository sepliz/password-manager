from fastapi import APIRouter, Form, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.databse import get_db
from app.models.credential import Credential
from app.utils.auth import get_current_user 
from app.utils.encryption import encrypt_password
import re 

router = APIRouter(prefix="/vault", tags=["vault"])

@router.post("/add")
def add_credential(
    service_name: str = Form(...),
    username:str = Form(...),
    password:str = Form(...),
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    if not re.match(r'^[\w\s\-_.]+$"', service_name):
        raise HTTPException(status_code=400, detail="Inavalid service name")
    if not re.match(r'^[\w\s\-_.]+$"', username):
        raise HTTPException(status_code=400, detail="Invalid username")
    ciphertext, nonce = encrypt_password(password)

    credential = Credential(
        service_name=service_name,
        username=username,
        encrypted_password=ciphertext,
        nonce=nonce,
        owner_id=current_user.id 

    )
    db.add(credential)
    db.commit()
    db.refresh(credential)

    return {
        "message": "Credential added successfully",
        "service_name": service_name
    }
