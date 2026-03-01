from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from controller import controller_auth
from schema.schema_auth import (
    CustomerSignup,
    CustomerLogin,
    ManufacturerSignup,
    ManufacturerLogin
)

router = APIRouter()

@router.post("/customer/signup")
def customer_signup(data: CustomerSignup, db: Session = Depends(get_db)):
    return controller_auth.customer_signup(data, db)

@router.post("/customer/login")
def customer_login(data: CustomerLogin, db: Session = Depends(get_db)):
    return controller_auth.customer_login(data, db)

@router.post("/manufacturer/signup")
def manufacturer_signup(data: ManufacturerSignup, db: Session = Depends(get_db)):
    return controller_auth.manufacturer_signup(data, db)

@router.post("/manufacturer/login")
def manufacturer_login(data: ManufacturerLogin, db: Session = Depends(get_db)):
    return controller_auth.manufacturer_login(data, db)

@router.post("/send-otp")
def send_otp(email: str, db: Session = Depends(get_db)):
    return controller_auth.send_otp(email, db)

@router.post("/reset-password")
def reset_password(email: str, otp: int, new_password: str, db: Session = Depends(get_db)):
    return controller_auth.reset_password(email, otp, new_password, db)