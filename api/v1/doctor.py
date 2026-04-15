from fastapi import APIRouter, HTTPException,status, Depends
from src.schemas.schemas_clinic import (
    DoctorCreate,DoctorRead,DoctorUpdate
)
from src.models.doctors import Doctor
from src.services.doctor_service import DoctorService
from core.dependencies import get_db
from sqlalchemy.orm import Session
from core.dependencies import get_current_user,require_admin

router = APIRouter(prefix="/doctors", tags=["Doctors"])

@router.post(
    "/",
    response_model=DoctorRead,
    status_code=status.HTTP_201_CREATED
)
def create_doctor(
    data: DoctorCreate,
    db: Session = Depends(get_db),
    user = Depends(require_admin)

):
    try:
        return DoctorService.create_doctor(db, data,user)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


@router.patch(
    "/{doctor_id}",
    response_model=DoctorRead
)
def update_doctor(
    doctor_id: int,
    data: DoctorUpdate,
    db: Session = Depends(get_db),
    user = Depends(require_admin)
):
    try:
        return DoctorService.update_doctor(db, doctor_id, data,user)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )


@router.delete(
    "/{doctor_id}",
    response_model=DoctorRead
)
def deactivate_doctor(
    doctor_id: int,
    db: Session = Depends(get_db),
    user = Depends(require_admin)
):
    try:
        return DoctorService.active_or_deactive(db, doctor_id,user)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
