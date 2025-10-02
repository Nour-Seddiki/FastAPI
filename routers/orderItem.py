from typing import Annotated
from database import SessionLocal
from sqlalchemy.orm import Session
from fastapi import FastAPI,Depends,HTTPException,Path,APIRouter
from models4 import OrderItem , Product ,Order
from starlette import status
from pydantic import BaseModel,Field
from .auth import get_current_user

router = APIRouter(
    prefix='/orderItem',
    tags=['orderItem']
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
db_dependency = Annotated[Session,Depends(get_db)]
user_dependency = Annotated[dict , Depends(get_current_user)]

class create_orderItem_request(BaseModel):
    name : str = Field(min_length=2 , max_length=19)
    quantity : int = Field(gt = 0)
    product_id : int 
    order_id : int

@router.post("/order_items",status_code=status.HTTP_201_CREATED)
async def create_order_item(user:user_dependency , db:db_dependency , data:create_orderItem_request):
    if user is None:
        raise HTTPException(status_code=401 , detail='Authentification failed')
    new_order_item = OrderItem(**data.dict())
    db.add(new_order_item)
    db.commit()


