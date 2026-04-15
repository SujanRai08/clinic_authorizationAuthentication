from sqlalchemy.orm import Mapped,mapped_column
from sqlalchemy import String, Boolean , Integer,ForeignKey,DateTime, Enum
from datetime import datetime, UTC,timedelta
from core.database import Base
from typing import Optional
from src.schemas.schemas_clinic import AppointmentStatus

class Appointment(Base):

    __tablename__ = "appointments"

    id: Mapped[int] = mapped_column(
        Integer, primary_key=True
    )
    patient_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("patients.id"), nullable=False, index=True
    )
    doctor_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("doctors.id"), nullable=False, index=True
    )
    appointment_time: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False
    )
    duration_minutes: Mapped[int] = mapped_column(
        Integer, nullable=False, default=30
    )
    status: Mapped[AppointmentStatus] = mapped_column(
        Enum(AppointmentStatus, name="appointment_status"),
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(UTC), nullable=False
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(UTC), onupdate=lambda: datetime.now(UTC), nullable=False
    )

    @property
    def end(self) -> datetime:
        return self.appointment_time + timedelta(minutes=self.duration_minutes)
