import os
from dotenv import load_dotenv 
from sqlalchemy import create_engine 
from sqlalchemy.orm import sessionmaker, declarative_base 

load_dotenv() 
POSTGRES_DB = os.getenv("POSTGRES_DB")

POSTGRES_USER = os.getenv("POSTGRES_USER")
POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD")
POSTGRES_HOST = os.getenv("POSTGRES_HOST")
POSTGRES_PORT = os.getenv("POSTGRES_PORT")

#base class 
class Base(declarative_base()): 
    pass



#create database engine 
engine = create_engine(f"postgresql://{POSTGRES_USER}:{POSTGRES_PASSWORD}@{POSTGRES_HOST}/{POSTGRES_DB}", echo=True,future=True)

# Create a session
Session = sessionmaker(bind=engine,autocommit=False, autoflush=False, future=True)


