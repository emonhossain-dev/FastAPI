from pydantic import BaseModel
from datetime import datetime


# 🔹 shared fields (NO id)
class UserBase(BaseModel):
    first_name: str
    last_name: str
    email: str


# 🔹 request body (create user)
class UserCreate(UserBase):
    password: str


# 🔹 response model
class UserResponse(UserBase):
    id: int
    created_at: datetime

    model_config = {
        "from_attributes": True
    }