from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base


class KYC(Base):
    __tablename__ = "kyc"

    id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(Integer, ForeignKey("customers.id"), unique=True)

    personal_details = Column(String)
    id_proof = Column(String)
    bank_details = Column(String)
    status = Column(String, default="pending")

    customer = relationship("Customer", back_populates="kyc")