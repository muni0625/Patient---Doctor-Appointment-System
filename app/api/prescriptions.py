from typing import List
from fastapi import APIRouter, status, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.prescription import PrescriptionRequestBody, PrescriptionResponce
from app.api.deps import get_db
from app.models.prescription import Prescription

router = APIRouter(prefix = '/prescription', tags = ['Prescription'])

@router.post('/Add', response_model = PrescriptionResponce, status_code = status.HTTP_201_CREATED)
def add_prescription(request_body: PrescriptionRequestBody, db: Session = Depends(get_db)):
    prescription = Prescription(**request_body.model_dump())
    db.add(prescription)
    db.commit()
    db.refresh(prescription)
    return prescription

@router.get('/', response_model = List[PrescriptionResponce], status_code = status.HTTP_200_OK)
def retrive_prescription(db: Session = Depends(get_db)):
    prescription = db.query(Prescription).all()
    return prescription

@router.get('/{prescription_id}', response_model = PrescriptionResponce, status_code = status.HTTP_200_OK)
def retrive_prescription(prescription_id: int, db: Session = Depends(get_db)):
    prescription_info = db.get(Prescription, prescription_id)
    if prescription_info is None:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = "Prescription Not Found")
    return prescription_info

@router.delete('/{prescription_id}', response_model = PrescriptionResponce, status_code = status.HTTP_200_OK)
def delete_prescription(prescription_id: int, db: Session = Depends(get_db)):
    prescription_info = db.get(Prescription, prescription_id)
    if prescription_info is None:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = "Prescription Not Found")
    db.delete(prescription_info)
    db.commit()
    return prescription_info

@router.put('/{prescription_id}', response_model = PrescriptionResponce, status_code = status.HTTP_200_OK)
def update_prescription(prescription_id: int, request_body: PrescriptionRequestBody, db: Session = Depends(get_db)):
    prescription_info = db.get(Prescription, prescription_id)
    if prescription_info is None:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = "Prescription Not Found")
    for key, value in request_body.model_dump().items():
        setattr(prescription_info, key, value)
    db.commit()
    db.refresh(prescription_info)
    return prescription_info