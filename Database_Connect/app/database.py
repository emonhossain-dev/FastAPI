from sqlalchemy import  create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base


SQLALCHEMY_DATABASE_URI = 'postgresql://postgres:admin@localhost/tast_manager'
engine = create_engine(SQLALCHEMY_DATABASE_URI)
SeasionLocal = sessionmaker(autocommit = False, autoflush = False, bind = engine)

Base = declarative_base()

def get_db():
    db = SeasionLocal()
    try:
        yield db
    finally:
        db.close()