from typing import Annotated
from database import SessionLocal
from sqlalchemy.orm import Session
from fastapi import FastAPI,Depends,HTTPException,Path,APIRouter
from models4 import Product,Category
from starlette import status
from pydantic import BaseModel,Field
from .auth import get_current_user

router = APIRouter(
    prefix='/product',
    tags=['product']
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
db_dependency = Annotated[Session,Depends(get_db)]
user_dependency = Annotated[dict , Depends(get_current_user)]

class CreateProductRequest(BaseModel):
    name : str = Field(min_length=3 , max_length=15)
    description : str = Field(min_length=3 , max_length=150)
    price : str
    stock : int = Field(gt=-1)
    category_id : int


@router.get("/products",status_code=status.HTTP_200_OK)
async def read_all(user:user_dependency,db:db_dependency):
    if user is None:
        raise HTTPException(status_code=401 , detail='Authentication failed')
    return db.query(Product).all()


@router.get("/product_by_id/{cat_id}/{pro_id}",status_code=status.HTTP_200_OK)
async def get_product_by_id(user:user_dependency , db:db_dependency , pro_id:int , cat_id:int):
    if user is None:
        raise HTTPException(status_code=401 , detail='Authentication failed')
    pro_model = db.query(Product).filter(Product.id == pro_id).filter(Category.id == cat_id).first()
    if pro_model is None:
        raise HTTPException(status_code=404 , detail='product not found')
    return pro_model


    