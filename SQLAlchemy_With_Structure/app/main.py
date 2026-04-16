from fastapi import FastAPI
from app.routes.users import create_user
from app.models.user_models import Base
from app.database.database import engine
from app.routes.users import router, create_user
from app.routes.users import router as user_router
from app.routes.login import router as login_user

app = FastAPI()

# DB create
Base.metadata.create_all(bind=engine)

# Router include
app.include_router(user_router)
app.include_router(login_user)