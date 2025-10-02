from typing import Annotated
from database import SessionLocal
from sqlalchemy.orm import Session
from fastapi import FastAPI,Depends,HTTPException,Path,APIRouter
from models4 import Order
from starlette import status
from pydantic import BaseModel,Field
from .auth import get_current_user
from enum import Enum

router = APIRouter(
    prefix='/Order',
    tags=['Order']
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



class CreateOrderRequest(BaseModel):
    total_price : int 
    status : StatusOrder
    


@router.post("/orders",status_code=status.HTTP_201_CREATED)
async def create_order(user:user_dependency ,db:db_dependency,data:CreateOrderRequest):
    if user is None:
        raise HTTPException(status_code=401 , detail='Authentication failed')
    new_Order = Order(**data.dict() , user_id = user.get('user_id'))
    db.add(new_Order)
    db.commit()


@router.get("/orders",status_code=status.HTTP_200_OK)
async def get_users_orders(user:user_dependency,db:db_dependency):
    if user is None:
        raise HTTPException(status_code=401 , detail='Authentication failed')
    order_model = db.query(Order).filter(user.get('user_id') == Order.user_id).all()
    if not order_model:
        raise HTTPException(status_code=404 , detail='order is empty')
    return order_model



@router.get("/order/{order_id}", status_code=status.HTTP_200_OK)
async def get_users_order_info(user:user_dependency , db:db_dependency, order_id:int):
    if user is None:
        raise HTTPException(status_code=401 , detail='Authentication failed')
    order_model = db.query(Order).filter( Order.id == order_id).first()
    if not order_model:
        raise HTTPException(status_code=404 , detail='order not found')
    return order_model



