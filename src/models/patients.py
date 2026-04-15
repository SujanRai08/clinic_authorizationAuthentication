from sqlalchemy.orm import Session,Mapped,mapped_column
from sqlalchemy import String, Boolean, Date, DateTime, Enum, Integer
from datetime import UTC, datetime
from core.database import Base
from src.schemas.schemas_clinic import GenderEnum

class Patient(Base):
    __tablename__ = "patients"

    id: Mapped[int] = mapped_column(
        Integer, primary_key=True
    )

    patient_code: Mapped[str] = mapped_column(
        String(50),
        unique=True,
        nullable=False,
        index=True
    )

    full_name: Mapped[str] = mapped_column(
        String(100), nullable=False
    )

    gender: Mapped[GenderEnum] = mapped_column(
        Enum(GenderEnum, name="gender_enum"),
        nullable=False
    )

    phone: Mapped[str] = mapped_column(
        String(15), unique=True, nullable=False
    )

    date_of_birth: Mapped[Date] = mapped_column(
        Date, nullable=False
    )

    district: Mapped[str] = mapped_column(
        String(100), nullable=False
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean, default=True, nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(UTC),
        nullable=False
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(UTC),
        onupdate=lambda: datetime.now(UTC),
        nullable=False
    )
