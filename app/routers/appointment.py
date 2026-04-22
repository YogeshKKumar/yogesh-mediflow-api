from fastapi import APIRouter, HTTPException
from app.database.db import SessionLocal
from app.database.models import Appointment, Doctor

# ✅ MUST be named router
router = APIRouter(prefix="/appointments", tags=["Appointments"])


@router.post("/")
def create_appointment(data: dict):
    db = SessionLocal()

    # check doctor exists and active
    doctor = db.query(Doctor).get(data["doctor_id"])
    if not doctor or not doctor.is_active:
        raise HTTPException(status_code=400, detail="Doctor not available")

    # prevent duplicate booking
    existing = db.query(Appointment).filter(
        Appointment.doctor_id == data["doctor_id"],
        Appointment.appointment_date == data["appointment_date"]
    ).first()

    if existing:
        raise HTTPException(status_code=400, detail="Already booked")

    new_appt = Appointment(**data)
    db.add(new_appt)
    db.commit()

    return {"message": "Appointment created"}


@router.get("/")
def get_appointments():
    db = SessionLocal()
    return db.query(Appointment).all()