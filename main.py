from database import engine
import models4
from fastapi import FastAPI
from routers import auth,user,product,category,admin,CartItem,order,orderItem,payment,review,wichlist



app = FastAPI()


models4.Base.metadata.create_all(bind=engine)

app.include_router(auth.router)
app.include_router(user.router)
app.include_router(admin.router)
app.include_router(CartItem.router)
app.include_router(category.router)
app.include_router(product.router)
app.include_router(order.router)
app.include_router(orderItem.router)
app.include_router(payment.router)
app.include_router(review.router)
app.include_router(wichlist.router)
