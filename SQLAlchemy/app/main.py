from fastapi import FastAPI, Depends, HTTPException
from starlette import status

from . database import get_db, engine
from . import models
from sqlalchemy.orm import Session


app = FastAPI()


models.Base.metadata.create_all(bind=engine)





@app.get("/")
def read_root(db: Session = Depends(get_db)):
    fetch_data = db.query(models.User).all()
    return {"status":"Success","Data":fetch_data}

@app.get("/users/{id}")
def read_root(id:int,db: Session = Depends(get_db)):
    fetch_data_id = db.query(models.User).filter(models.User.id == id).first()

    if fetch_data_id == None:
        raise HTTPException(status_code=404, detail="User Invalid")

    return {"status":"Success","Data":fetch_data_id}


@app.post("/users")
def create_user(user: UserSchemy, db: Session = Depends(get_db)):
    new_user = models.User(
        username = user.username,
        email = user.email,
        password = user.password
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user



# @app.put("/update/{id}")
# def update_method(id:int, update_data : UserSchemy, db: Session = Depends(get_db)):
#
#     #ekhne first e data id dhore check kortiche je data ase ki na
#     update_query = db.query(models.User).filter(models.User.id == id)
#
#     #jodi data thake tahole first e je data pacche oi data niye astiche
#     update_data_id = update_query.first()
#
#
#     if not update_data_id:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail= f"User {id} Invalid")
#
#     update_data_updated = update_data.model_dump()
#     update_query.update(update_data_updated, synchronize_session=False)
#     db.commit()
#     db.refresh(update_data)
#     return {"status": "Updated Successfully","Data":update_data}




# ====================== Update Endpoint ======================
@app.put("/update/{id}",)
def update_method(id: int, update_data: UserSchemy, db: Session = Depends(get_db)):

    # 1. ডাটাবেস থেকে ইউজার খুঁজে বের করো
    user = db.query(models.User).filter(models.User.id == id).first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {id} not found"
        )

    # 2. নতুন তথ্য দিয়ে আপডেট করো
    user.username = update_data.username
    user.email = update_data.email
    user.password = update_data.password        # updated_at আপডেট করা খুব জরুরি

    # 3. Commit + Refresh
    db.commit()
    db.refresh(user)        # ← এখানে SQLAlchemy model (user) refresh করা হয়েছে

    return {"status" : "Data Succesfully Updated" ,"Data":user}




@app.delete("/delete/{id}",)
def delete_method(id: int, db: Session = Depends(get_db)):
    delete_query = db.query(models.User).filter(models.User.id == id).first()
    if not delete_query:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {id} not found"
            )
    db.delete(delete_query)
    db.commit()
    return {"status" : "Data Succesfully Deleted" ,"Data":delete_query}