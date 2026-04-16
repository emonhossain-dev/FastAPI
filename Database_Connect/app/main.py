from fastapi import FastAPI,Depends, HTTPException
from pygments.lexers import data
from datetime import datetime
from pydantic import BaseModel


from . import models
from sqlalchemy.orm import Session
from . database import engine,get_db


app = FastAPI()

models.Base.metadata.create_all(bind=engine)


class UserSchema(BaseModel):
    username : str
    name : str
    email :  str
    password : str




@app.get("/")
def root(db: Session = Depends(get_db)):
    return {"status": "Success"}



@app.post("/users", response_model=None)
def create_user(user: UserSchema, db: Session = Depends(get_db)):
    new_user = models.User(

        name=user.name,
        username=user.username,
        email=user.email,
        password=user.password,  # পরে hash করবে
        active=True,  # ← Fixed
        confirmed_at=datetime.utcnow(),  # ← Fixed
        updated_at=datetime.utcnow()
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)


    return {"status": "Success", "Data": new_user}
