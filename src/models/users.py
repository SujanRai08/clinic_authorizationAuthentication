from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy.orm import Mapped,mapped_column
from core.database import Base

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    email: Mapped[str] = mapped_column(String, unique=True, nullable=False, index=True)
    hashed_password: Mapped[str] = mapped_column(String, nullable=False)
    role: Mapped[str] = mapped_column(String, default="user")  # admin / doctor / user
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
