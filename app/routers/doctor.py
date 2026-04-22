from fastapi import APIRouter, HTTPException
from app.database.db import SessionLocal
from app.database.models import Doctor

router = APIRouter(prefix="/doctors", tags=["Doctors"])


@router.post("/")
def create_doctor(doctor: dict):
    db = SessionLocal()
    new_doc = Doctor(**doctor)
    db.add(new_doc)
    db.commit()
    return {"message": "Doctor created"}


@router.get("/")
def get_doctors(specialization: str = None):
    db = SessionLocal()
    if specialization:
        return db.query(Doctor).filter(Doctor.specialization == specialization).all()
    return db.query(Doctor).all()


@router.put("/{doctor_id}")
def update_doctor(doctor_id: int, data: dict):
    db = SessionLocal()
    doc = db.query(Doctor).get(doctor_id)

    if not doc:
        raise HTTPException(status_code=404, detail="Doctor not found")

    for key, value in data.items():
        setattr(doc, key, value)

    db.commit()
    return {"message": "Doctor updated"}


@router.delete("/{doctor_id}")
def delete_doctor(doctor_id: int):
    db = SessionLocal()
    doc = db.query(Doctor).get(doctor_id)

    if not doc:
        raise HTTPException(status_code=404, detail="Doctor not found")

    db.delete(doc)
    db.commit()
    return {"message": "Doctor deleted"}