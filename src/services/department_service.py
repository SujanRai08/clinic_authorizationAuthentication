from src.models.departments import Department
from src.schemas.schemas_clinic import DepartmentCreate
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from typing import List
from src.models.users import User


class DepartmentService:

    @staticmethod
    def create_department(db: Session, data: DepartmentCreate,current_user: User) -> Department:
        department = Department(
            name=data.name,
            description=data.description
        )
        db.add(department)

        try:
            db.commit()
        except IntegrityError:
            db.rollback()
            raise ValueError("Department already exists")

        db.refresh(department)
        return department
    
    @staticmethod
    def list_departments(db: Session) -> List[Department]:
        return db.query(Department).all()
    
    @staticmethod
    def get_department_by_id(db:Session, department_id: int,current_user: User) -> Department:
        department = db.query(Department).filter(Department.id == department_id).first()
        if not department:
            raise ValueError("Department not found")

        return department