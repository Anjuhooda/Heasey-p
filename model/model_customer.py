from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from database import Base


class Customer(Base):
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    email = Column(String, unique=True, index=True)
    password = Column(String)
    otp = Column(Integer, nullable=True)                    

    cart_items = relationship("CartItem", back_populates="customer")
    orders = relationship("Order", back_populates="customer")
    reviews = relationship("Review", back_populates="customer")
    kyc = relationship("KYC", back_populates="customer", uselist=False)