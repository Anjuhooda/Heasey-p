from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from controller import controller_customer
from schema.schema_customer import CustomerCreateSchema, CustomerUpdateSchema

router = APIRouter()

# Create customer
@router.post("/customer")
def create_customer(data: CustomerCreateSchema, db: Session = Depends(get_db)):
    return controller_customer.create_customer(data, db)

# Get customer profile
@router.get("/customer/{customer_id}")
def get_customer(customer_id: int, db: Session = Depends(get_db)):
    return controller_customer.get_customer(customer_id, db)

# Update customer profile
@router.put("/customer/{customer_id}")
def update_customer(customer_id: int, data: CustomerUpdateSchema, db: Session = Depends(get_db)):
    return controller_customer.update_customer(customer_id, data, db)

# Delete customer
@router.delete("/customer/{customer_id}")
def delete_customer(customer_id: int, db: Session = Depends(get_db)):
    return controller_customer.delete_customer(customer_id, db)