from sqlalchemy.orm import session
from app.database import get_db
from app import models, schemas
from app.security import hash_password, create_access_token
from fastapi import FastAPI, APIRouter, Depends, HTTPException
from app.schemas import Reg


app = FastAPI()
router = APIRouter()

@router.post("/register")
def person_reg():
    
