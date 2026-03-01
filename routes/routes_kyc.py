from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from controller import controller_kyc
from schema.schema_kyc import (
    PersonalDetailsSchema,
    IDProofSchema,
    BankDetailsSchema
)

router = APIRouter()

@router.post("/kyc/personal-details")
def upload_personal_details(data: PersonalDetailsSchema, db: Session = Depends(get_db)):
    return controller_kyc.upload_personal_details(data, db)

@router.post("/kyc/id-proof")
def upload_id_proof(data: IDProofSchema, db: Session = Depends(get_db)):
    return controller_kyc.upload_id_proof(data, db)

@router.post("/kyc/bank-details")
def upload_bank_details(data: BankDetailsSchema, db: Session = Depends(get_db)):
    return controller_kyc.upload_bank_details(data, db)