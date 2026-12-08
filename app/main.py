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


@app.post("/users/", response_model=UserCreate, tags=["Users"])
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    # Check if the username or email already exists
    existing_user = db.query(User).filter((User.username == user.username) | (User.email == user.email)).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Username or email already exists")
    
    # Create a new User instance
    new_user = User(
        username=user.username,
        email=user.email,
        password_hash=user.password  # In a real application, you should hash the password before storing it
    )
    
    # Add the new user to the database
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    return new_user








