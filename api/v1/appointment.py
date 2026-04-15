from fastapi import APIRouter, HTTPException, Depends, status
from src.services.appointment_service import AppointmentService
from src.schemas.schemas_clinic import (AppointmentCreate,AppointmentRead,AppointmentStatusUpdate)
from sqlalchemy.orm import Session
from core.dependencies import get_db
from typing import List
from src.models.appointments import Appointment
from datetime import datetime
from core.dependencies import get_current_user,require_admin

router = APIRouter(prefix="/appointments", tags=["Appointments"])

@router.post("/", response_model=AppointmentRead, status_code=status.HTTP_201_CREATED)
def create_appointment(
    data: AppointmentCreate,
    db: Session = Depends(get_db),
    user = Depends(require_admin)
):
    try:
        return AppointmentService.create_appointment(db, data,user)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.patch("/{appointment_id}/reschedule", response_model=AppointmentRead)
def reschedule_appointment(
    appointment_id: int,
    new_start: datetime,
    new_duration: int,
    db: Session = Depends(get_db),
    user = Depends(require_admin)
):
    try:
        return AppointmentService.reschedule_appointment(
            db, appointment_id, new_start, new_duration,user
        )
    except ValueError as e:
        raise HTTPException(status_code=409, detail=str(e))


@router.delete("/{appointment_id}", response_model=AppointmentRead)
def cancel_appointment(
    appointment_id: int,
    db: Session = Depends(get_db),
    user =  Depends(require_admin),

):
    try:
        return AppointmentService.appointment_cancel(db, appointment_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.patch("/{appointment_id}/status", response_model=AppointmentRead)
def update_appointment_status(
    appointment_id: int,
    data: AppointmentStatusUpdate,
    db: Session = Depends(get_db),
    user =  Depends(require_admin),
):
    try:
        return AppointmentService.appointment_status_update(
            db, appointment_id, data,user
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/my-appointments", response_model=List[AppointmentRead])
def my_appointments(
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if user.role != "doctor":
        raise HTTPException(status_code=403, detail="Forbidden")
    
    appointments = db.query(Appointment).filter(
        Appointment.doctor_id == user.id
    ).all()
    return appointments
