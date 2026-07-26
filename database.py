from sqlalchemy import create_engine,text
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base




db_url = "postgresql+psycopg://postgres:1234@localhost:5432/fastapi_db"
engine = create_engine(db_url)
Base = declarative_base()
SessionLocal = sessionmaker(autocommit = False , autoflush= False , bind= engine)