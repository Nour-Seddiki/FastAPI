from typing import Annotated
from database import SessionLocal
from sqlalchemy.orm import Session
from fastapi import FastAPI,Depends,HTTPException,Path,APIRouter
from models4 import Order,Payment
from starlette import status
from pydantic import BaseModel,Field
from .auth import get_current_user
from enum import Enum

router = APIRouter(
    prefix='/payment',
    tags=['payment']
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


class create_payments_request(BaseModel):
    order_id : int = Field(gt = 0)
    product_name : str 
    amount : int
    provider : str
    status : str = Field(default='pending')

class Update_status(BaseModel):
    status : str

@router.post("/ctreate_payment",status_code=status.HTTP_201_CREATED)
async def create_payment(user:user_dependency , db:db_dependency , data:create_payments_request):
    if user is None:
        raise HTTPException(status_code=401 , detail='Authentication failed')
    payment_model = Payment(**data.dict() , user_id = user.get("user_id"))
    db.add(payment_model)
    db.commit()


@router.get("/payment/{pay_id}",status_code=status.HTTP_200_OK)
async def get_payment_by_id(user:user_dependency , db:db_dependency,pay_id:int):
    if user is None:
        raise HTTPException(status_code=401 , detail='Authentication failed')
    payment_model = db.query(Payment).filter(Payment.id == pay_id).first()
    if payment_model is None:
       raise HTTPException(status_code=404 , detail='payment not found')
    return payment_model




  
    

