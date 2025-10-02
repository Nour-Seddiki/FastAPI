from typing import Annotated
from database import SessionLocal
from sqlalchemy.orm import Session
from fastapi import FastAPI,Depends,HTTPException,Path,APIRouter
from models4 import CartItem,Product,User
from starlette import status
from pydantic import BaseModel,Field
from .auth import get_current_user

router = APIRouter(
    prefix='/CartItem',
    tags=['CartItem']
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
db_dependency = Annotated[Session,Depends(get_db)]
user_dependency = Annotated[dict , Depends(get_current_user)]

class CartItemCreate(BaseModel):
    name : str = Field(min_length=2 , max_length= 20)
    product_id: int
    quantity: int



@router.post("/cart",status_code=status.HTTP_200_OK)
async def add_product(user:user_dependency,db:db_dependency , item:CartItemCreate):
    if user is None:
        raise HTTPException(status_code=401 , detail='Authentication failed')
    pro_model = db.query(Product).filter(Product.id == item.product_id).first()
    if pro_model is None:
        raise HTTPException(status_code=404 , detail='product not found')
    if pro_model.stock < item.quantity :
        raise HTTPException(status_code=404 , detail='stock not enough')
    cart = db.query(User.id == user.get('user_id')).filter(Product.id == item.product_id).first()
    if cart :
        CartItem.quantity += item.quantity
    
    new_cart = CartItem(
        user_id = user.get('user_id'),
        name = item.name,
        product_id = item.product_id,
        quantity  = item.quantity
        )
    db.add(new_cart)
    db.commit()
    db.refresh(new_cart)

@router.get("/",status_code=status.HTTP_200_OK)
async def get_user_cart(user:user_dependency,db:db_dependency):
   if user is None:
        raise HTTPException(status_code=401 , detail='Authentication failed')
   cart = db.query(CartItem).filter(CartItem.user_id == user.get("user_id")).all()
   if not cart :
       raise HTTPException(status_code=404 , detail='cart is empty')
   return cart

@router.put("/cart/{cart_id}",status_code=status.HTTP_202_ACCEPTED)
async def update_quantity(user:user_dependency , db : db_dependency,item:CartItemCreate , cart_id:int):
    if user is None:
        raise HTTPException(status_code=401 , detail='Authentication failed')
    cart = db.query(CartItem).filter(CartItem.id == cart_id).first()
    if not cart :
       raise HTTPException(status_code=404 , detail='product cart not found')
    cart.quantity = item.quantity
    db.add(cart)
    db.commit()

@router.delete("/cart/{cart_id}",status_code=status.HTTP_202_ACCEPTED)
async def delete_cart(user:user_dependency , db:db_dependency,cart_id:int):
    if user is None:
        raise HTTPException(status_code=401 , detail='Authentication failed')
    cart = db.query(CartItem).filter(CartItem.id == cart_id).first()
    if not cart :
       raise HTTPException(status_code=404 , detail='cart is empty')
    db.delete(cart)
    db.commit()



       





