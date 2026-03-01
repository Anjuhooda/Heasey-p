from fastapi import FastAPI
from database import Base, engine
from routes.routes_auth import router as auth_router
from routes.routes_customer import router as customer_router
from routes.routes_manufacture import router as manufacturer_router
from routes.routes_brand import router as brand_router
from routes.routes_category import router as category_router
from routes.routes_product import router as product_router
from routes.routes_cart import router as cart_router
from routes.routes_order import router as order_router
from routes.routes_kyc import router as kyc_router
from routes.routes_review import router as review_router

Base.metadata.create_all(bind=engine)

# FastAPI app
app = FastAPI()

app.include_router(auth_router)
app.include_router(customer_router)
app.include_router(manufacturer_router)
app.include_router(brand_router)
app.include_router(category_router)
app.include_router(product_router)
app.include_router(cart_router)
app.include_router(order_router)
app.include_router(kyc_router)
app.include_router(review_router)