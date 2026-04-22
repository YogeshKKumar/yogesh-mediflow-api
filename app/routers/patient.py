from fastapi import APIRouter
from app.database.db import SessionLocal
from app.database.models import Patient

router = APIRouter(prefix="/patients", tags=["Patients"])


@router.post("/")
def create_patient(patient: dict):
    db = SessionLocal()
    new_patient = Patient(**patient)
    db.add(new_patient)
    db.commit()
    return {"message": "Patient created"}


@router.get("/")
def get_patients(search: str = None):
    db = SessionLocal()
    if search:
        return db.query(Patient).filter(Patient.name.contains(search)).all()
    return db.query(Patient).all()