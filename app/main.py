from fastapi import FastAPI
from app.database.db import Base, engine
from app.routers import doctor, patient, appointment, auth

# create tables
Base.metadata.create_all(bind=engine)


app = FastAPI(title="MediFlow API")

# include routers
app.include_router(auth.router)
app.include_router(doctor.router)
app.include_router(patient.router)
app.include_router(appointment.router)