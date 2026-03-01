from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from controller import controller_order
from schema.schema_order import OrderCreateSchema

router = APIRouter()

# Place order
@router.post("/order")
def place_order(data: OrderCreateSchema, db: Session = Depends(get_db)):
    return controller_order.place_order(data, db)

# Order history
@router.get("/order/customer/{customer_id}")
def order_history(customer_id: int, db: Session = Depends(get_db)):
    return controller_order.order_history(customer_id, db)

# Get all orders
@router.get("/order")
def get_all_orders(db: Session = Depends(get_db)):
    return controller_order.get_all_orders(db)

# Cancel order
@router.delete("/order/{order_id}")
def cancel_order(order_id: int, db: Session = Depends(get_db)):
    return controller_order.cancel_order(order_id, db)