from fastapi import FastAPI, HTTPException, status, Response, Depends, APIRouter
from sqlalchemy.orm import Session
from app.schemas.user_schemas import UserCreate, UserResponse
from app.database.database import get_db
from app.models.user_models import User_Table
from app.utils.password_hash import hash_password

router = APIRouter(
    prefix="/api",
    tags=["users"],
)

@router.post("/user", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(userCreate:UserCreate, db : Session=Depends(get_db)):

    existing_user = db.query(User_Table).filter(User_Table.email == userCreate.email).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already exists"
        )

    hashed_password = hash_password(userCreate.password)
    userCreate.password = hashed_password

    new_user = User_Table(**userCreate.model_dump())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user
