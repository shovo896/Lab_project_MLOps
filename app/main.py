##CRUD application for MLOps project 

import os 
from fastapi import FastAPI, Depends, HTTPException 
from dotenv import load_dotenv 
from sqlalchemy.orm import Session
from app.database import Session, engine, Base
from app.models import User
from .database import Session, engine, Base
from .models import User 
from .schemas import UserCreate ,UserResponse, UserUpdate 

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
        password_hash=user.password  # do hash 
    )
    
    # Add the new user to the database
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    return new_user




#read : Get all users 
@app.get("/users/", response_model=list[UserCreate], tags=["Users"])
def list_users(db: Session = Depends(get_db)):
    return db.query(User).all()


@app.get("/users/{user_id}",response_model=UserCreate, tags=["Users"])
def list_users(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user



@app.put("/users/{user_id}", response_model=UserCreate, tags=["Users"])
def get_user(user_id:int ,db:Sesssion=Depends(get_db)):
    user = db.get(User).filter(User.id == user_id).first()
    if not user:  
        raise HTTPException(status_code=404, detail="User not found")
    return user




##update user 
@app.put("/users/{user_id}", response_model=UserCreate, tags=["Users"])
def update_user(user_id: int, user_update: UserCreate, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Update the user's attributes
    user.username = user_update.username
    user.email = user_update.email
    user.password_hash = user_update.password  # do hash 
    
    db.commit()
    db.refresh(user)
    
    return user



#update user 
@app.put("/users/{user_id}", response_model=UserCreate, tags=["Users"])
def update_user(user_id: int, user_update: UserUpdate, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    #not email or username is provided
    if user_update.username is None and user_update.email is None and user_update.password is None:
        raise HTTPException(status_code=400, detail="No update fields provided")
    
    
    # Update the user's attributes if provided
    if user_update.username is not None:
        user.username = user_update.username
    if user_update.email is not None:
        user.email = user_update.email
    if user_update.password is not None:
        user.password_hash = user_update.password  # do hash 
        
    db.add(user)
    
    db.commit()
    db.refresh(user)
    
    return user

#delete user 
@app.delete("/users/{user_id}", response_model=UserCreate, tags=["Users"],status_code=204)
def delete_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    db.delete(user)
    db.commit()
    
    return None 























