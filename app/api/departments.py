from typing import List
from fastapi import APIRouter, status, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.department import DepartmentRequestBody, DepartmentResponse
from app.api.deps import get_db
from app.models.department import Department

router = APIRouter(prefix = '/departments', tags = ['Departments'])

@router.post('/Create', response_model = DepartmentResponse, status_code = status.HTTP_201_CREATED)
def create_department(request_body: DepartmentRequestBody, db: Session = Depends(get_db)):
    parsed_dept = Department(**request_body.model_dump())
    db.add(parsed_dept)
    db.commit()
    db.refresh(parsed_dept)
    return parsed_dept

@router.get('/', response_model = List[DepartmentResponse], status_code = status.HTTP_200_OK)
def retrieve_departments(db : Session = Depends(get_db)):
    departments = db.query(Department).all()
    return departments

@router.get('/{department_id}', response_model = DepartmentResponse, status_code = status.HTTP_200_OK)
def retrieve_department(department_id: int, db: Session = Depends(get_db)):
    department_info = db.query(Department).get(department_id)
    if not department_info:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = 'Department Not Found')
    else:
        return department_info

@router.delete('/{department_id}', response_model = DepartmentResponse, status_code = status.HTTP_200_OK)
def delete_department(department_id: int, db: Session = Depends(get_db)):
    department_info = db.query(Department).get(department_id)
    if not department_info:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = 'Department Not Found')
    else:
        db.delete(department_info)
        db.commit()
        return department_info

@router.put('/{department_id}', response_model = DepartmentResponse, status_code = status.HTTP_200_OK)
def update_department(department_id: int, request_body: DepartmentRequestBody, db: Session = Depends(get_db)):
    department_info = db.query(Department).get(department_id)
    if not department_info:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = "Department Not Found")
    for key, value in request_body.model_dump().items():
        setattr(department_info, key, value)
    db.commit()
    db.refresh(department_info)
    return department_info