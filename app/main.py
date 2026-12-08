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

