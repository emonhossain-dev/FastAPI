from fastapi import FastAPI, HTTPException, status, Response, Depends, APIRouter
from sqlalchemy.orm import Session
from app.schemas.login_schamas import Userlogin, LoginResponse
from app.database.database import get_db
from app.models.user_models import User_Table
from app.utils.password_hash import hash_password

router = APIRouter(
    prefix="/api",
    tags=["users"],
)

@router.post("/login")
def login_user(userlogin: Userlogin, db: Session = Depends(get_db)):

    user = db.query(User_Table).filter(User_Table.email == userlogin.email).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")




    return { 'login':'Login Successful'}

