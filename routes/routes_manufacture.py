from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from controller import controller_manufacture
from schema.schema_manufacture import (
    ManufacturerCreateSchema,
    ManufacturerUpdateSchema
)

router = APIRouter()

# Create manufacturer
@router.post("/manufacturer")
def create_manufacturer(data: ManufacturerCreateSchema, db: Session = Depends(get_db)):
    return controller_manufacture.create_manufacturer(data, db)

# Get manufacturer profile
@router.get("/manufacturer/{manufacturer_id}")
def get_manufacturer(manufacturer_id: int, db: Session = Depends(get_db)):
    return controller_manufacture.get_manufacturer(manufacturer_id, db)

# Update manufacturer profile
@router.put("/manufacturer/{manufacturer_id}")
def update_manufacturer(
    manufacturer_id: int,
    data: ManufacturerUpdateSchema,
    db: Session = Depends(get_db)
):
    return controller_manufacture.update_manufacturer(manufacturer_id, data, db)

# Delete manufacturer
@router.delete("/manufacturer/{manufacturer_id}")
def delete_manufacturer(manufacturer_id: int, db: Session = Depends(get_db)):
    return controller_manufacture.delete_manufacturer(manufacturer_id, db)

# Get products by manufacturer (RELATION API)
@router.get("/manufacturer/{manufacturer_id}/products")
def get_products_by_manufacturer(manufacturer_id: int, db: Session = Depends(get_db)):
    return controller_manufacture.get_products_by_manufacturer(manufacturer_id, db)