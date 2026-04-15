from sqlalchemy.orm import Mapped,mapped_column
from sqlalchemy import String, Boolean , Integer,ForeignKey,DateTime
from datetime import datetime, UTC
from core.database import Base
from typing import Optional


class Doctor(Base):

    __tablename__ = "doctors"

    id: Mapped[int] = mapped_column(
        Integer, primary_key=True
    )

    full_name: Mapped[str] = mapped_column(
        String(100), nullable=False
    )
    department_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("departments.id"), nullable=False, index=True
    )
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id"),nullable=False, index=True)

    specialization: Mapped[Optional[str]] = mapped_column(
        String(100), nullable=True
    )

    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(UTC), nullable=False
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(UTC), onupdate=lambda: datetime.now(UTC), nullable=False
    )