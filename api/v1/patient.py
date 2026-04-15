from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session
from typing import List

from core.dependencies import get_db
from src.services.patient_service import PatientService
from src.schemas.schemas_clinic import (
    PatientRead,
    PatientCreate,
    PatientUpdate
)
from core.dependencies import get_current_user,require_admin

router = APIRouter(prefix="/patients", tags=["Patients"])


@router.post(
    "/",
    response_model=PatientRead,
    status_code=status.HTTP_201_CREATED
)
def create_patient(
    data: PatientCreate,
    db: Session = Depends(get_db),
    user = Depends(require_admin)
):
    try:
        return PatientService.create_patient(db, data,user)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.patch("/{patient_id}", response_model=PatientRead)
def update_patient(
    patient_id: int,
    data: PatientUpdate,
    db: Session = Depends(get_db),
    user = Depends(require_admin)
):
    try:
        return PatientService.update_patient(db, patient_id, data,user)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

    
@router.get("/", response_model=List[PatientRead])
def list_patients(db: Session = Depends(get_db), user = Depends(get_current_user)):
    return PatientService.list_patients(db)


@router.get("/{patient_id}", response_model=PatientRead)
def get_patient_by_id(
    patient_id: int,
    db: Session = Depends(get_db)
):
    try:
        return PatientService.get_patient_by_id(db, patient_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.delete("/{patient_id}", response_model=PatientRead)
def soft_delete_patient(
    patient_id: int,
    db: Session = Depends(get_db),
    user = Depends(require_admin)
):
    try:
        return PatientService.soft_delete(db, patient_id,user)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
