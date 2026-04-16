from sqlalchemy import Column, Integer, String, text, TIMESTAMP
from app.database.database import get_db, Base
from datetime import datetime

class User_Table(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    first_name = Column(String)
    last_name = Column(String)
    email = Column(String, unique=True)
    password = Column(String)
    created_at = Column(TIMESTAMP(timezone=True), nullable=False, server_default=text('now()'))
