from fastapi import APIRouter
from app.api import patients, departments, doctors, doctor_schedules, appointments, prescriptions

api_router = APIRouter()

api_router.include_router(patients.router)
api_router.include_router(departments.router)
api_router.include_router(doctors.router)
api_router.include_router(doctor_schedules.router)
api_router.include_router(appointments.router)
api_router.include_router(prescriptions.router)
