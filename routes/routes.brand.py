from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from controller import controller_brand
from schema.schema_brand import BrandCreateSchema

router = APIRouter()

# ======================== Create Brand ========================
@router.post("/brand")
def create_brand(data: BrandCreateSchema, db: Session = Depends(get_db)):
    return controller_brand.create_brand(data, db)

# ======================== Get All Brands ========================
@router.get("/brand")
def get_all_brands(db: Session = Depends(get_db)):
    return controller_brand.get_all_brands(db)

# ======================== Get Products by Brand ========================
@router.get("/brand/{brand_id}/products")
def get_products_by_brand(brand_id: int, db: Session = Depends(get_db)):
    return controller_brand.get_products_by_brand(brand_id, db)