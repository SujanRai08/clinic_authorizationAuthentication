from fastapi import FastAPI
from contextlib import asynccontextmanager

from api.v1.patient import router as patient_router
from api.v1.department import router as department_router
from api.v1.doctor import router as doctor_router
from api.v1.appointment import router as appointment_router
from api.v1.auth import router as auth_router
from core.database import engine, Base

# IMPORTANT: import models so metadata is registered
from src.models.patients import Patient
from src.models.departments import Department
from src.models.doctors import Doctor


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup logic
    Base.metadata.create_all(bind=engine)
    yield
    # Shutdown logic (if needed)


app = FastAPI(
    title="Clinic Hospital Backend Development",
    lifespan=lifespan
)

app.include_router(patient_router, prefix="/api/v1",responses={404: {"description": "Not found"}})   
app.include_router(department_router, prefix="/api/v1",responses={404: {"description": "Not found"}})
app.include_router(doctor_router, prefix="/api/v1",responses={404: {"description": "Not found"}})
app.include_router(appointment_router, prefix="/api/v1",responses={404: {"description": "Not found"}})
app.include_router(auth_router, prefix="/api/v1",responses={404: {"description": "Not found"}})