from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from typing import List
from datetime import datetime,UTC
from src.models.patients import Patient
from src.schemas.schemas_clinic import PatientCreate, PatientUpdate
from src.models.users import User


class PatientService:
    @staticmethod
    def _get_active_patient(db: Session, patient_id: int) -> Patient:
        patient = (
            db.query(Patient)
            .filter(
                Patient.id == patient_id,
                Patient.is_active == True
            )
            .first()
        )
        if not patient:
            raise ValueError("Patient not found")
        return patient

    @staticmethod
    def create_patient(db: Session, data: PatientCreate,current_user: User) -> Patient:
        patient = Patient(
            patient_code=PatientService._generate_patient_code(db),
            full_name=data.full_name,
            gender=data.gender,
            phone=data.phone,
            date_of_birth=data.date_of_birth,
            district=data.district,
        )
        db.add(patient)

        try:
            db.commit()
        except IntegrityError:
            db.rollback()
            raise ValueError("Failed to create patient")

        db.refresh(patient)
        return patient

    @staticmethod
    def update_patient(
        db: Session,
        patient_id: int,
        data: PatientUpdate,
        current_user: User
    ) -> Patient:
        patient = PatientService._get_active_patient(db, patient_id)

        update_data = data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(patient, field, value)

        db.commit()
        db.refresh(patient)
        return patient

    @staticmethod
    def list_patients(db: Session) -> List[Patient]:
        return (
            db.query(Patient)
            .filter(Patient.is_active == True)
            .all()
        )

    @staticmethod
    def get_patient_by_id(db: Session, patient_id: int) -> Patient:
        return PatientService._get_active_patient(db, patient_id)

    @staticmethod
    def soft_delete(db: Session, patient_id: int,current_user: User) -> Patient:
        patient = PatientService._get_active_patient(db, patient_id)
        patient.is_active = False
        db.commit()
        db.refresh(patient)
        return patient
    
    @staticmethod
    def _generate_patient_code(db: Session) -> str:
        count = db.query(Patient).count() + 1
        today = datetime.now(UTC).strftime("%Y%m%d")
        return f"PAT-{today}-{count:04d}"
