from typing import Annotated
from database import SessionLocal
from sqlalchemy.orm import Session
from fastapi import FastAPI,Depends,HTTPException,Path,APIRouter
from models4 import Product,Wishlist,User
from starlette import status
from pydantic import BaseModel,Field
from .auth import get_current_user
from enum import Enum

router = APIRouter(
    prefix='/wichlist',
    tags=['whichlist']
)
class StatusOrder(str, Enum):
    pending = "pending"
    shipped = "shipped"
    delivered = "delivered"

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
db_dependency = Annotated[Session,Depends(get_db)]
user_dependency = Annotated[dict , Depends(get_current_user)]


class create_wichlist_request(BaseModel):
    product_name : str 
    product_id:int

@router.post("/wichlist",status_code=status.HTTP_201_CREATED)
async def add_product_to_wichlist(user:user_dependency , db:db_dependency , data:create_wichlist_request):
    if user is None:
        raise HTTPException(status_code=401 , detail='Authentication failed')
    pro_model = db.query(Product).filter(Product.id == data.product_id).first()
    if pro_model is None:
        raise HTTPException(status_code=404 , detail='product not found')
    new_wichlist = Wishlist(
        user_id = user.get("user_id"),
        product_name = data.product_name,
        product_id = data.product_id
    )
    db.add(new_wichlist)
    db.commit()

@router.get("/wichlist",status_code=status.HTTP_200_OK)
async def cet_all_user_wichlist(user:user_dependency , db:db_dependency):
    if user is None:
        raise HTTPException(status_code=401 , detail='Authentication failed')
    wichlist_model = db.query(Wishlist).filter(Wishlist.user_id == user.get("user_id")).all()
    if wichlist_model is None:
        raise HTTPException(status_code=404 , detail='wichlist is empty')
    wichlist = [
        {
            "product_name": wish.product_name
        }
    for wish in wichlist_model
    ]
    return wichlist


@router.delete("/wichlist/{wish_id}",status_code=status.HTTP_202_ACCEPTED)
async def delete_wishlist(user:user_dependency , db:db_dependency , wish_id:int):
    if user is None:
        raise HTTPException(status_code=401 , detail='Authentication failed')
    wichlist_model = db.query(Wishlist).filter(Wishlist.id == wish_id).filter(Wishlist.user_id == user.get("user_id")).first()
    if wichlist_model is None:
        raise HTTPException(status_code=404 , detail='wishlist not found')
    db.delete(wichlist_model)
    db.commit()


