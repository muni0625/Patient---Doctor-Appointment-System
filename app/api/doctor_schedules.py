from typing import List
from fastapi import APIRouter, status, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.doctor_schedule import DoctScheduleRequestBody, DoctScheduleResponse
from app.api.deps import get_db
from app.models.doctor_schedule import DoctorSchedule

router = APIRouter(prefix = '/doctor_schedule', tags = ['Doctor_Schedules'])

@router.post('/Add', response_model = DoctScheduleResponse, status_code = status.HTTP_201_CREATED)
def create_schedule(request_body: DoctScheduleRequestBody, db: Session = Depends(get_db)):
    schedule = DoctorSchedule(**request_body.model_dump())
    db.add(schedule)
    db.commit()
    db.refresh(schedule)
    return schedule

@router.get('/', response_model = List[DoctScheduleResponse], status_code = status.HTTP_200_OK)
def retrive_schedule(db: Session = Depends(get_db)):
    doct_schedule = db.query(DoctorSchedule).all()
    return doct_schedule

@router.get('/{schedule_id}', response_model = DoctScheduleResponse, status_code = status.HTTP_200_OK)
def retrieve_schedule(schedule_id: int, db: Session = Depends(get_db)):
    schedule_info = db.query(DoctorSchedule).get(schedule_id)
    if not schedule_info:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = 'Doctor Schedule Not Found')
    else:
        return schedule_info

@router.delete('/{schedule_id}', response_model = DoctScheduleResponse, status_code = status.HTTP_200_OK)
def delete_schedule(schedule_id: int, db: Session = Depends(get_db)):
    schedule_info = db.query(DoctorSchedule).get(schedule_id)
    if not schedule_info:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = 'Doctor Schedule Not Found')
    else:
        db.delete(schedule_info)
        db.commit()
        return schedule_info

@router.put('/{schedule_id}', response_model = DoctScheduleResponse, status_code = status.HTTP_200_OK)
def update_doctor(schedule_id: int, request_body: DoctScheduleRequestBody, db: Session = Depends(get_db)):
    schedule_info = db.query(DoctorSchedule).get(schedule_id)
    if not schedule_info:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = "Doctor Schedule Not Found")
    for key, value in request_body.model_dump().items():
        setattr(schedule_info, key, value)
    db.commit()
    db.refresh(schedule_info)
    return schedule_info
