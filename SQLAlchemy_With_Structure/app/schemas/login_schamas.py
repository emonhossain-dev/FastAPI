from pydantic import BaseModel
from datetime import datetime

class Userlogin(BaseModel):
    email: str
    password: str


class LoginResponse(Userlogin):
    email: str
    password: str

    model_config = {
        "from_attributes": True
    }
