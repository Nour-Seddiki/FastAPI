from typing import Annotated
from database import SessionLocal
from sqlalchemy.orm import Session
from fastapi import FastAPI,Depends,HTTPException,Path,APIRouter
from models4 import Review
from starlette import status
from pydantic import BaseModel,Field
from .auth import get_current_user
from enum import Enum

router = APIRouter(
    prefix='/review',
    tags=['review']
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

class create_review_request(BaseModel):
    product_id :int 
    product_name : str 
    rating :int = Field(gt=0 , lt=6)
    comment : str


@router.post("/review",status_code=status.HTTP_201_CREATED)
async def create_review(user:user_dependency , db:db_dependency,data:create_review_request):
    if user is None:
        raise HTTPException(status_code=401 , detail='Authentication failed')
    new_review = Review(**data.dict(),user_id = user.get("user_id"))
    db.add(new_review)
    db.commit()

@router.get("reviews/product/{pro_name}",status_code=status.HTTP_200_OK)
async def get_product_review(user:user_dependency , db:db_dependency ,pro_name:str):
    if user is None:
        raise HTTPException(status_code=401 , detail='Authentication failed')
    pro_review = db.query(Review).filter(Review.product_name == pro_name).all()
    if pro_review is None:
        raise HTTPException(status_code=404 , detail='review not found') 
    reviews = [
        {
            "product_name": review.product_name,
            "rating": review.rating,
            "comment": review.comment
        }
    for review in pro_review
    ]
    return reviews



@router.get("reviews/user",status_code=status.HTTP_200_OK)
async def  get_user_review(user:user_dependency , db:db_dependency):
    if user is None:
        raise HTTPException(status_code=401 , detail='Authentication failed')
    user_review = db.query(Review).filter(Review.user_id == user.get('user_id')).all()
    if user_review is None:
        raise HTTPException(status_code=404 , detail='review not found') 
    return user_review



@router.delete("reviews/user/{rev_id}",status_code=status.HTTP_200_OK)
async def  delete_user_review(user:user_dependency , db:db_dependency,rev_id:int):
    if user is None:
        raise HTTPException(status_code=401 , detail='Authentication failed')
    user_review = db.query(Review).filter(Review.id == rev_id).filter(Review.user_id == user.get('user_id')).first()
    if user_review is None:
        raise HTTPException(status_code=404 , detail='review not found') 
    db.delete(user_review)
    db.commit()

