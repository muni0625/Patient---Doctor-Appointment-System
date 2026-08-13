from typing import List
from fastapi import APIRouter, status, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.doctor import DoctorRequestBody, DoctorResponse
from app.api.deps import get_db
from app.models.doctor import Doctor

router = APIRouter(prefix = '/doctors', tags = ['Doctors'])

@router.post('/Add', response_model = DoctorResponse, status_code = status.HTTP_201_CREATED)
def add_doctor(request_body: DoctorRequestBody, db: Session = Depends(get_db)):
    parsed_doc = Doctor(**request_body.model_dump())
    db.add(parsed_doc)
    db.commit()
    db.refresh(parsed_doc)
    return parsed_doc

@router.get('/', response_model = List[DoctorResponse], status_code = status.HTTP_200_OK)
def retrieve_doctors(db : Session = Depends(get_db)):
    doctors = db.query(Doctor).all()
    return doctors

@router.get('/{doctor_id}', response_model = DoctorResponse, status_code = status.HTTP_200_OK)
def retrieve_doctors(doctor_id: int, db: Session = Depends(get_db)):
    doctor_info = db.query(Doctor).get(doctor_id)
    if not doctor_info:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = 'Doctor Not Found')
    else:
        return doctor_info

@router.delete('/{doctor_id}', response_model = DoctorResponse, status_code = status.HTTP_200_OK)
def delete_doctor(doctor_id: int, db: Session = Depends(get_db)):
    doctor_info = db.query(Doctor).get(doctor_id)
    if not doctor_info:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = 'Doctor Not Found')
    else:
        db.delete(doctor_info)
        db.commit()
        return doctor_info

@router.put('/{doctor_id}', response_model = DoctorResponse, status_code = status.HTTP_200_OK)
def update_doctor(doctor_id: int, request_body: DoctorRequestBody, db: Session = Depends(get_db)):
    doctor_info = db.query(Doctor).get(doctor_id)
    if not doctor_info:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = "Doctor Not Found")
    for key, value in request_body.model_dump().items():
        setattr(doctor_info, key, value)
    db.commit()
    db.refresh(doctor_info)
    return doctor_info