from typing import Annotated
from database import SessionLocal
from sqlalchemy.orm import Session
from fastapi import FastAPI,Depends,HTTPException,Path,APIRouter
from models4 import User,Category,Product,Order,OrderItem ,Payment,Review,Wishlist
from starlette import status
from pydantic import BaseModel,Field
from .auth import get_current_user
from .category import CreateCategoryRequest
from .product import CreateProductRequest
from .order import CreateOrderRequest , StatusOrder
from .orderItem import create_orderItem_request
from .payment import Update_status

router = APIRouter(
    prefix="/admin",
    tags=["admin"]
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

db_dependency = Annotated[Session,Depends(get_db)]
user_dependency = Annotated[dict , Depends(get_current_user)]

@router.get("/user_by_id/{user_id}",status_code=status.HTTP_200_OK)
async def get_user_by_id(user:user_dependency,db:db_dependency,user_id:int):
    if user is None or user.get('user_role') != 'admin':
        raise HTTPException(status_code=401 , detail='Authentication failed')
    user_model = db.query(User).filter(User.id == user_id).first()
    if user_model is None:
        raise HTTPException(status_code=404 , detail='user not found')
    return user_model


@router.delete("/delete_user/{user_id}",status_code=status.HTTP_202_ACCEPTED)
async def delete_user(user:user_dependency,db:db_dependency,user_id:int):
    if user is None or user.get('user_role') != 'admin':
        raise HTTPException(status_code=401 , detail='Authentication failed')
    user_model = db.query(User).filter(User.id == user_id).first()
    if user_model is None:
        raise HTTPException(status_code=404 , detail='user not found')
    db.query(User).filter(User.id == user_id).delete()
    db.commit()


 #============================ Category ============================================
@router.post("/create_category",status_code=status.HTTP_201_CREATED)
async def create_category(category:CreateCategoryRequest,user:user_dependency,db:db_dependency):
    if user is None or user.get('user_role') != 'admin':
        raise HTTPException(status_code=401 , detail='Authentication failed')
    new_category = Category(**category.dict())
    db.add(new_category)
    db.commit()


@router.put("/update_category/{cat_id}",status_code=status.HTTP_202_ACCEPTED)
async def update_category(user:user_dependency,db:db_dependency, cat_id:int, updated_category:CreateCategoryRequest):
    if user is None or user.get('user_role') != 'admin':
        raise HTTPException(status_code=401 , detail='Authentication failed')
    cat_model = db.query(Category).filter(Category.id == cat_id).first()
    if cat_model is None:
        raise HTTPException(status_code=404 , detail='Category not found')
    cat_model.name = updated_category.name
    db.add(cat_model)
    db.commit()


@router.delete("/delete_category/{cat_id}",status_code=status.HTTP_202_ACCEPTED)
async def delete_category(user:user_dependency, db:db_dependency, cat_id:int):
    if user is None or user.get('user_role') != 'admin':
        raise HTTPException(status_code=401 , detail='Authentication failed')
    cat_model = db.query(Category).filter(Category.id == cat_id).first()
    if cat_model is None:
        raise HTTPException(status_code=404 , detail='Category not found')
    db.query(Category).filter(Category.id == cat_id).delete()
    db.commit()

# =================================== Product ==============================

@router.post("/create_product",status_code=status.HTTP_201_CREATED)
async def create_product(user:user_dependency, db:db_dependency,data:CreateProductRequest):
    if user is None or user.get('user_role') != 'admin':
        raise HTTPException(status_code=401 , detail='Authentication failed')
    category = db.query(Category).filter(Category.id == data.category_id).first()
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    new_product = Product(**data.dict() )
    db.add(new_product)
    db.commit()


@router.put("/update_product/{pro_id}",status_code=status.HTTP_202_ACCEPTED)
async def update_product(user:user_dependency, db:db_dependency,pro_id:int,updated_product:CreateProductRequest):
    if user is None or user.get('user_role') != 'admin':
        raise HTTPException(status_code=401 , detail='Authentication failed')
    product_model = db.query(Product).filter(Product.id == pro_id).first()
    if product_model is None:
        raise HTTPException(status_code=404 , detail='product not found')
    product_model.name = updated_product.name
    product_model.description = updated_product.description
    product_model.price = updated_product.price
    product_model.stock = updated_product.stock
    db.add(product_model)
    db.commit()


@router.delete("/delete_product/{pro_id}" , status_code=status.HTTP_202_ACCEPTED)
async def delete_product(user:user_dependency , db:db_dependency , pro_id:int):
    if user is None or user.get('user_role') != 'admin':
        raise HTTPException(status_code=401 , detail='Authentication failed')
    product_model = db.query(Product).filter(Product.id == pro_id).first()
    if product_model is None:
        raise HTTPException(status_code=404 , detail='product not found')
    db.query(Product).filter(Product.id == pro_id).delete()
    db.commit()


#======================== Order =================================================
    
@router.put("/order/{order_id}",status_code=status.HTTP_202_ACCEPTED)
async def update_order_status(user:user_dependency , db:db_dependency , data: CreateOrderRequest,order_id:int):
    if user is None or user.get('user_role') != 'admin':
        raise HTTPException(status_code=401 , detail='Authentication failed')
    order_model = db.query(Order).filter(Order.id == order_id).first()
    if order_model is None:
        raise HTTPException(status_code=404 , detail='product not found')
    order_model.status = data.status
    db.add(order_model)
    db.commit()

# =================================== Order item ================================
@router.get("/order_items/{item_id}",status_code=status.HTTP_200_OK)
async def get_order_detail(user:user_dependency , db:db_dependency , item_id:int):
    if user is None or user.get('user_role') != 'admin':
        raise HTTPException(status_code=401 , detail='Authentication failed')
    orderItem_model = db.query(OrderItem).filter(OrderItem.id == item_id).first()
    if orderItem_model is None:
        raise HTTPException(status_code=404 , detail='item not found')
    return orderItem_model


@router.get("/orders/{order_id}/items",status_code=status.HTTP_200_OK)
async def get_item_belong_to_order(user:user_dependency , db:db_dependency ,order_id:int):
    if user is None :
        raise HTTPException(status_code=401 , detail='Authentication failed')
    order_model = db.query(Order).filter(Order.id == order_id).first()
    if order_model is None:
        raise HTTPException(status_code=404 , detail='order not found')
    if user.get('user_role') != 'admin' and user.get("user_id") != order_model.user_id:
        raise HTTPException(status_code=403 , detail='unauthoraized')
    order_item_model = db.query(OrderItem).filter(OrderItem.order_id == order_id).all()
    if not order_item_model:
       raise HTTPException(status_code=404 , detail='order item is empty') 
    return order_item_model


@router.put("/order-items/{item_id}",status_code=status.HTTP_202_ACCEPTED)
async def update_order_item(user:user_dependency , db:db_dependency , updated_order_item:create_orderItem_request , item_id:int):
    if user is None :
        raise HTTPException(status_code=401 , detail='Authentication failed')
    order_item_model = db.query(OrderItem).filter(OrderItem.id == item_id).first()
    if order_item_model is None:
        raise HTTPException(status_code=404 , detail='order item not found')
    order_item_owner = db.query(Order).filter(Order.id == order_item_model.order_id).first()
    if order_item_owner is None:
        raise HTTPException(status_code=404 , detail='order  not found')
    if order_item_owner.user_id != user.get("user_id") and user.get("user_role") != "admin":
     raise HTTPException(status_code=401, detail="Not authorized")
    order_item_model.name = updated_order_item.name
    order_item_model.order_id = updated_order_item.order_id
    order_item_model.product_id = updated_order_item.product_id
    order_item_model.quantity = updated_order_item.quantity
    db.add(order_item_model)
    db.commit()


#========================= payment ==========================


@router.put("/payments/{pay_id}",status_code=status.HTTP_202_ACCEPTED)
async def update_payment(user:user_dependency , db:db_dependency,updated_payment:Update_status , pay_id:int):
    if user is None or user.get('user_role') != 'admin':
        raise HTTPException(status_code=401 , detail='Authentication failed')
    payment_model = db.query(Payment).filter(Payment.id == pay_id).first()
    if payment_model is None:
        raise HTTPException(status_code=404 , detail='payment not found')
    payment_model.status = updated_payment.status
    db.add(payment_model)
    db.commit()

@router.delete("/payments/{pay_id}",status_code=status.HTTP_202_ACCEPTED)
async def delete_payment(user:user_dependency , db:db_dependency , pay_id :int):
    if user is None or user.get('user_role') != 'admin':
        raise HTTPException(status_code=401 , detail='Authentication failed')
    payment_model = db.query(Payment).filter(Payment.id == pay_id).first()
    if payment_model is None:
        raise HTTPException(status_code=404 , detail='payment not found')
    db.delete(payment_model)
    db.commit()

@router.get("/payment",status_code=status.HTTP_200_OK)
async def get_Payments(user:user_dependency,db:db_dependency):
   if user is None or user.get('user_role') != 'admin':
     raise HTTPException(status_code=401 , detail='Authentication failed')
   payment_model = db.query(Payment).all()
   return payment_model


    
#=========================== Review ============================


@router.get("reviews/product/{pro_id}",status_code=status.HTTP_200_OK)
async def get_product_review(user:user_dependency , db:db_dependency ,pro_id:int):
    if user is None or user.get('user_role') != 'admin':
        raise HTTPException(status_code=401 , detail='Authentication failed')
    pro_review = db.query(Review).filter(Review.product_id == pro_id).all()
    if pro_review is None:
        raise HTTPException(status_code=404 , detail='review not found') 
    return pro_review

@router.get("reviews/user/{user_id}",status_code=status.HTTP_200_OK)
async def  get_user_review(user:user_dependency , db:db_dependency , user_id:int):
    if user is None or user.get('user_role') != 'admin':
        raise HTTPException(status_code=401 , detail='Authentication failed')
    user_review = db.query(Review).filter(Review.user_id == user_id).all()
    if user_review is None:
        raise HTTPException(status_code=404 , detail='review not found') 
    return user_review

@router.delete("reviews/user/{rev_id}",status_code=status.HTTP_200_OK)
async def  delete_user_review(user:user_dependency , db:db_dependency,rev_id:int):
    if user is None or user.get('user_role') != 'admin':
        raise HTTPException(status_code=401 , detail='Authentication failed')
    user_review = db.query(Review).filter(Review.id == rev_id).first()
    if user_review is None:
        raise HTTPException(status_code=404 , detail='review not found') 
    db.delete(user_review)
    db.commit()


# ============================ wishlist ====================================================

@router.delete("/wichlist/{wish_id}",status_code=status.HTTP_202_ACCEPTED)
async def delete_wishlist(user:user_dependency , db:db_dependency , wish_id:int):
    if user is None:
        raise HTTPException(status_code=401 , detail='Authentication failed')
    wichlist_model = db.query(Wishlist).filter(Wishlist.id == wish_id).first()
    if wichlist_model is None:
        raise HTTPException(status_code=404 , detail='wishlist not found')
    db.delete(wichlist_model)
    db.commit()
    


@router.get("/wichlist",status_code=status.HTTP_200_OK)
async def cet_all_user_wichlist(user:user_dependency , db:db_dependency):
    if user is None:
        raise HTTPException(status_code=401 , detail='Authentication failed')
    wichlist_model = db.query(Wishlist).all()
    if wichlist_model is None:
        raise HTTPException(status_code=404 , detail='wichlist is empty')
    return wichlist_model

  
    
@router.get("/wichlist/{user_id}",status_code=status.HTTP_200_OK)
async def cet_all_user_wichlist(user:user_dependency , db:db_dependency , user_id:int):
    if user is None:
        raise HTTPException(status_code=401 , detail='Authentication failed')
    wichlist_model = db.query(Wishlist).filter(Wishlist.user_id == user_id).all()
    if wichlist_model is None:
        raise HTTPException(status_code=404 , detail='wichlist is empty')
    return wichlist_model 


    




