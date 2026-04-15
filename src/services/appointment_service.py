from src.schemas.schemas_clinic import AppointmentCreate,AppointmentStatus,AppointmentStatusUpdate
from src.models.appointments import Appointment
from src.models.patients import Patient
from src.models.doctors import Doctor
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from src.services.patient_service import PatientService
from src.services.doctor_service import DoctorService
from datetime import datetime, timedelta
from src.models.users import User

class AppointmentService:
    @staticmethod
    def create_appointment(db: Session, data: AppointmentCreate,current_user: User):
        # validate patient & doctor
        PatientService._get_active_patient(db, data.patient_id)
        DoctorService._get_current_active(db, data.doctor_id)
        AppointmentService._check_doctor_availability(db,data.doctor_id,data.appointment_time,data.duration_minutes)
        appointment = Appointment(
            patient_id=data.patient_id,
            doctor_id=data.doctor_id,
            appointment_time=data.appointment_time,
            duration_minutes=data.duration_minutes,
            status=AppointmentStatus.scheduled
        )
        db.add(appointment)
        try:
            db.commit()
        except IntegrityError:
            db.rollback()
            raise ValueError("Failed to create appointment")

        db.refresh(appointment)
        return appointment

    @staticmethod
    def _check_doctor_availability(db: Session, doctor_id: int, new_start_time: datetime, new_duration_minutes: int) -> Appointment:
        new_end = new_start_time + timedelta(minutes = new_duration_minutes)
        existing_appointments = (
            db.query(Appointment)
            .filter(
                Appointment.doctor_id == doctor_id,
                Appointment.status == AppointmentStatus.scheduled
            )
            .all()
        )
        for appt in existing_appointments:
            if new_start_time < appt.end and new_end > appt.appointment_time:
                raise ValueError(
                    f"Doctor already has an appointment from "
                    f"{appt.appointment_time} to {appt.end}"
                )

    @staticmethod
    def reschedule_appointment(db: Session, appointment_id: int, new_start_time: datetime, new_duration: int, current_user: User ) -> Appointment:
        appointment = db.query(Appointment).filter(Appointment.id == appointment_id).first()
        if not appointment:
            raise ValueError("Appointment not found")
        AppointmentService._check_doctor_availability(
            db=db,
            doctor_id=appointment.doctor_id,
            new_start_time=new_start_time,
            new_duration_minutes=new_duration
        )
        appointment.appointment_time = new_start_time
        appointment.duration_minutes = new_duration

        db.commit()
        db.refresh(appointment)

        return appointment
    
    @staticmethod
    def _get_active_appointment(db: Session, appointment_id: int) -> Appointment:
        appointment = db.query(Appointment).filter(Appointment.id == appointment_id).first()
        if not appointment:
            raise ValueError("Appointment not found")
        return appointment
    
    @staticmethod
    def appointment_cancel(db: Session, appointment_id: int,current_user: User):
        appointment = AppointmentService._get_active_appointment(db,appointment_id)
        if appointment.status != AppointmentStatus.scheduled:
            raise ValueError("Only scheduled appointments can be cancelled")
        appointment.status = AppointmentStatus.cancelled
        db.commit()
        db.refresh(appointment)

        return appointment
    

        
    @staticmethod
    def appointment_status_update(db: Session, appointment_id:int, data: AppointmentStatusUpdate,current_user: User):
        appointment = AppointmentService._get_active_appointment(db, appointment_id)

        # Optional: enforce business rule
        if appointment.status == AppointmentStatus.cancelled:
            raise ValueError("Cannot update status of a cancelled appointment")

        appointment.status = data.status
        db.commit()
        db.refresh(appointment)
        return appointment




