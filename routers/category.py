from typing import Annotated
from database import SessionLocal
from sqlalchemy.orm import Session
from fastapi import FastAPI,Depends,HTTPException,Path,APIRouter
from models4 import User,Category
from starlette import status
from pydantic import BaseModel,Field
from .auth import get_current_user

router = APIRouter(
    prefix='/Category',
    tags=['Category']
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
db_dependency = Annotated[Session,Depends(get_db)]
user_dependency = Annotated[dict , Depends(get_current_user)]

class CreateCategoryRequest(BaseModel):
    name : str = Field(min_length=3 , max_length=15)

@router.get("/Categories",status_code=status.HTTP_200_OK)
async def read_all_categories(user:user_dependency,db:db_dependency):
    if user is None:
        raise HTTPException(status_code=401 , detail='Authentication failed')
    return db.query(Category).all()
@router.get("/category_by_id/{cat_id}")
async def get_category_by_id(user:user_dependency , db:db_dependency,cat_id:int):
    if user is None:
        raise HTTPException(status_code=401 , detail='Authentication failed')
    cat_model = db.query(Category).filter(Category.id == cat_id).first()
    if cat_model is None:
        raise HTTPException(status_code=404, detail='category not found')
    return cat_model


