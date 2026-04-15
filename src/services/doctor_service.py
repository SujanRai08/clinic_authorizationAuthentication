from src.schemas.schemas_clinic import DoctorCreate,DoctorUpdate
from src.models.doctors import Doctor
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from src.models.users import User

class DoctorService:

    @staticmethod
    def create_doctor(db: Session, data: DoctorCreate,current_user: User) -> Doctor:
        doctor = Doctor(
            full_name = data.full_name,
            department_id = data.department_id,
            specialization = data.specialization 
        )
        db.add(doctor)
        try:
            db.commit()
        except IntegrityError:
            db.rollback()
            raise ValueError("Doctor creation failed")
        db.refresh(doctor)
        return doctor

    @staticmethod
    def _get_current_active(db: Session, doctor_id: int) -> Doctor:
        doctor = (
            db.query(Doctor)
            .filter(Doctor.id == doctor_id, Doctor.is_active == True)
            .first()
        )
        if not doctor:
            raise ValueError("Doctor not found")
        return doctor

    @staticmethod
    def assign_department(db: Session, doctor_id: int, department_id: int,current_user: User) -> Doctor:
        doctor = DoctorService._get_current_active(db, doctor_id)
        doctor.department_id = department_id
        db.add(doctor)
        db.commit()
        db.refresh(doctor)
        return doctor

    @staticmethod
    def update_doctor(db: Session, doctor_id: int, data: DoctorUpdate,current_user: User) -> Doctor:
        doctor = DoctorService._get_current_active(db, doctor_id)
        update_data = data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(doctor, field, value)
        db.commit()
        db.refresh(doctor)
        return doctor

    @staticmethod
    def active_or_deactive(db: Session, doctor_id: int,current_user: User) -> Doctor:
        doctor = DoctorService._get_current_active(db, doctor_id)
        doctor.is_active = False
        db.add(doctor)
        db.commit()
        db.refresh(doctor)
        return doctor
