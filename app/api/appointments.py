from datetime import date
from typing import List
from fastapi import APIRouter, status, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.appointment import AppointmentCreate, AppointmentsRequestBody, AppointmentsResponse
from app.api.deps import get_db
from app.models.appointment import Appointment

router = APIRouter(prefix = '/appointment', tags = ['Appointment'])

@router.post('/Create', response_model = AppointmentsResponse, status_code = status.HTTP_201_CREATED)
def create_appointment(request_body: AppointmentCreate, db: Session = Depends(get_db)):
    appointment = Appointment(**request_body.model_dump())
    db.add(appointment)
    db.commit()
    db.refresh(appointment)
    return appointment

@router.get('/', response_model = List[AppointmentsResponse], status_code = status.HTTP_200_OK)
def retrive_appointment(db: Session = Depends(get_db)):
    appointments = db.query(Appointment).all()
    return appointments

@router.get('/{appointment_id}', response_model = AppointmentsResponse, status_code = status.HTTP_200_OK)
def retrive_appointment(appointment_id: int, db: Session = Depends(get_db)):
    appointment_info = db.get(Appointment, appointment_id)
    if appointment_info is None:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = "Appointment Not Found")
    return appointment_info

@router.delete('/{appointment_id}', response_model = AppointmentsResponse, status_code = status.HTTP_200_OK)
def delete_appointment(appointment_id: int, db: Session = Depends(get_db)):
    appointment_info = db.get(Appointment, appointment_id)
    if appointment_info is None:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = "Appointment Not Found")
    db.delete(appointment_info)
    db.commit()
    return appointment_info

@router.put('/{appointment_id}', response_model = AppointmentsResponse, status_code = status.HTTP_200_OK)
def update_appointment(appointment_id: int,request_body: AppointmentsRequestBody, db: Session = Depends(get_db)):
    appointment_info = db.get(Appointment, appointment_id)
    if appointment_info is None:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = "Appointment Not Found")
    if request_body.appointment_date != appointment_info.appointment_date and request_body.appointment_date < date.today():
        raise HTTPException(status_code=422, detail="Appointment date cannot be in the past")
    for key, value in request_body.model_dump().items():
        setattr(appointment_info, key, value)
    db.commit()
    db.refresh(appointment_info)
    return appointment_info