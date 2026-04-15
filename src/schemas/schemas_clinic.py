# Create Read Update
from pydantic import BaseModel
from datetime import datetime,date
from typing import Optional
from enum import Enum
# patients

class GenderEnum(str, Enum):
    male = "male"
    female = "female"
    other = "other"


class PatientCreate(BaseModel):
    full_name: str
    gender: GenderEnum
    phone: str
    date_of_birth: date
    district: str


class PatientRead(BaseModel):
    id: int
    patient_code: str
    full_name: str
    gender: GenderEnum
    phone: str
    date_of_birth: date
    district: str
    is_active: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class PatientUpdate(BaseModel):
    full_name: Optional[str] = None
    gender: Optional[GenderEnum] = None
    phone: Optional[str] = None
    date_of_birth: Optional[date] = None
    district: Optional[str] = None

# Departments
class DoctorCreate(BaseModel):
    full_name: str
    department_id: int
    specialization: Optional[str] = None

class DoctorRead(BaseModel):
    id: int
    full_name: str
    department_id: int
    specialization: Optional[str]
    is_active: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class DoctorUpdate(BaseModel):
    full_name: Optional[str]
    department_id: Optional[int]
    specialization: Optional[str]



# departments
class DepartmentCreate(BaseModel):
    name: str
    description: Optional[str] = None


class DepartmentRead(BaseModel):
    id: int
    name: str
    description: Optional[str]
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


# appointments
class AppointmentStatus(str, Enum):
    scheduled = "scheduled"
    completed = "completed"
    cancelled = "cancelled"

class AppointmentCreate(BaseModel):
    patient_id: int
    doctor_id: int
    appointment_time: datetime
    duration_minutes: int = 30


class AppointmentRead(BaseModel):
    id: int
    patient_id: int
    doctor_id: int
    appointment_time: datetime
    duration_minutes: int
    status: AppointmentStatus
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class AppointmentReschedule(BaseModel):
    appointment_time: datetime


class AppointmentStatusUpdate(BaseModel):
    status: AppointmentStatus

