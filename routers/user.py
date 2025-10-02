from fastapi import APIRouter,Depends,HTTPException
from pydantic import BaseModel
from models4 import User 
from typing import Annotated
from database import SessionLocal
from sqlalchemy.orm import Session
from starlette import status
from .auth import get_current_user,bcrypt_context

router = APIRouter(
    prefix='/user',
    tags=['user']
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
db_dependency = Annotated[Session,Depends(get_db)]
user_dependency = Annotated[dict , Depends(get_current_user)]
class userVerification(BaseModel):
    password : str
    new_password : str

@router.get("/",status_code=status.HTTP_200_OK)
async def get_user_info(user:user_dependency,db:db_dependency):
    if user is None:
        raise HTTPException(status_code=401 , detail = 'Authentication failed')
    user_model = db.query(User).filter(User.id == user.get('user_id')).first()
    if user_model is None:
        raise HTTPException(status_code=404 , detail='user not found')
    return user_model

@router.put("/change_password",status_code=status.HTTP_202_ACCEPTED)
async def change_password(user : user_dependency , db:db_dependency , data:userVerification):
    if user is None:
        raise HTTPException(status_code=401 , detail = 'Authentication failed')
    user_model = db.query(User).filter(User.id == user.get('user_id')).first()
    if user_model is None:
        raise HTTPException(status_code=404 , detail='user not found')
    if not bcrypt_context.verify(data.password , user_model.hashed_password):
        raise HTTPException(status_code=401 , detail = 'Authentication failed')
    user_model.hashed_password = bcrypt_context.hash(data.new_password)
    db.add(user_model)
    db.commit()


    

    

