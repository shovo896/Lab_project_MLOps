##CRUD application for MLOps project 

import os 
from fastapi import FastAPI, Depends, HTTPException 
from dotenv import load_dotenv 
from sqlalchemy.orm import Session
from app.database import Session, engine, Base
from app.models import User
from .database import Session, engine, Base
from .models import User 
from .schemas import UserCreate 

load_dotenv()

app=FastAPI(title="MLOps CRUD Application", description="A simple CRUD application for MLOps project", version="1.0.0")

#dependency to get the database session 
def get_db(): 
    db=Session()
    try: 
        yield db 
    finally: 
        db.close()
        
        
        
        
#health check endpoint 
@app.get("/health", tags=["Health Check"])
def health_check():
    return {"status": "ok"}


