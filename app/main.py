##CRUD application for MLOps project 

import os 
from fastapi import FastAPI, Depends, HTTPException 
from dotenv import load_dotenv 
from sqlalchemy.orm import Session
from app.database import Session, engine, Base
from app.models import User
from .database import Session, engine, Base
from .models import User 


