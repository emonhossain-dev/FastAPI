from pydantic import BaseModel


class UserSchemy(BaseModel):
    username : str
    email : str
    password : str