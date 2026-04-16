from sqlalchemy import Column, String, Integer, Float, Boolean, DateTime
from . database import Base


class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    name = Column(String, nullable=False)
    username = Column(String, nullable=True )
    email = Column(String, nullable=False, unique=True)
    password = Column(String, nullable=False)
    active = Column(Boolean, )
    confirmed_at = Column(DateTime,)
    updated_at = Column(DateTime, )

    class Config:
        from_attributes = True
