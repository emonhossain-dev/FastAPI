from sqlalchemy import create_engine
from sqlalchemy.dialects import postgresql
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base


SQLALCHEMY_DATABASE_URI = 'postgresql://postgres:admin@localhost/tast_manager'
engine = create_engine(SQLALCHEMY_DATABASE_URI)
Base = declarative_base()
LocalSessionmaker = sessionmaker(autoflush=False, autocommit=False, bind=engine)


def get_db():
    db = LocalSessionmaker()
    try:
        yield db
    finally:
        db.close()

