from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from database import Base


class Manufacturer(Base):
    __tablename__ = "manufacturers"

    id = Column(Integer, primary_key=True, index=True)
    company_name = Column(String)
    email = Column(String, unique=True, index=True)
    password = Column(String)

    products = relationship("Product", back_populates="manufacturer")