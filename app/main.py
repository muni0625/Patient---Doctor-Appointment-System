from pathlib import Path

from dotenv import load_dotenv
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from sqlalchemy.exc import IntegrityError

load_dotenv()

from fastapi import FastAPI
from app.database import engine, Base
from app.models.patient import Patient
from app.models.department import Department
from app.models.doctor import Doctor
from app.models.doctor_schedule import DoctorSchedule
from app.models.appointment import Appointment
from app.models.prescription import Prescription
from app.api.router import api_router

app = FastAPI(title = "Patients - Doctors Appointment System")

Base.metadata.create_all(bind = engine)

@app.exception_handler(IntegrityError)
async def handle_integrity_error(request, exc):
    return JSONResponse(
        status_code=409,
        content={"detail": "The change conflicts with an existing record or a database constraint."},
    )


app.include_router(api_router, prefix = "/api")


frontend = Path(__file__).resolve().parents[1] / "frontend"
app.mount("/", StaticFiles(directory=frontend, html=True), name="frontend")
