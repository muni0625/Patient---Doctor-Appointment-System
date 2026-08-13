from typing import List
from fastapi import APIRouter, status, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.patient import PatientRequestBody, PatientResponse
from app.api.deps import get_db
from app.models.patient import Patient

router = APIRouter(prefix = '/patients', tags = ['Patients'])

@router.post('/register', response_model = PatientResponse, status_code = status.HTTP_201_CREATED)
def register_patient(request_body: PatientRequestBody, db: Session = Depends(get_db)):
    parsed_patient = Patient(**request_body.model_dump())
    db.add(parsed_patient)
    db.commit()
    db.refresh(parsed_patient)
    return parsed_patient

@router.get('/', response_model = List[PatientResponse], status_code = status.HTTP_200_OK)
def retrieve_patients(db : Session = Depends(get_db)):
    patients = db.query(Patient).all()
    return patients

@router.get('/{patient_id}', response_model = PatientResponse, status_code = status.HTTP_200_OK)
def retrieve_patient(patient_id: int, db: Session = Depends(get_db)):
    patient_info = db.query(Patient).get(patient_id)
    if not patient_info:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = 'Patient Not Found')
    else:
        return patient_info

@router.delete('/{patient_id}', response_model = PatientResponse, status_code = status.HTTP_200_OK)
def delete_patient(patient_id: int, db: Session = Depends(get_db)):
    patient_info = db.query(Patient).get(patient_id)
    if not patient_info:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = 'Patient Not Found')
    else:
        db.delete(patient_info)
        db.commit()
        return patient_info

@router.put('/{patient_id}', response_model = PatientResponse, status_code = status.HTTP_200_OK)
def update_patient(patient_id: int, request_body: PatientRequestBody, db: Session = Depends(get_db)):
    patient_info = db.query(Patient).get(patient_id)
    if not patient_info:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = "Patient Not Found")
    for key, value in request_body.model_dump().items():
        setattr(patient_info, key, value)
    db.commit()
    db.refresh(patient_info)
    return patient_info

    