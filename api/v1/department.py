from fastapi import APIRouter, HTTPException, Depends, status
from src.services.department_service import DepartmentService
from src.schemas.schemas_clinic import (DepartmentCreate, DepartmentRead)
from sqlalchemy.orm import Session
from core.dependencies import get_db
from typing import List
from core.dependencies import require_admin



router = APIRouter(prefix="/departments", tags=["Departments"])

@router.post("/", response_model=DepartmentRead, status_code=status.HTTP_201_CREATED)
def create_department(data:DepartmentCreate,  db: Session = Depends(get_db), user = Depends(require_admin)):
    try:
        return DepartmentService.create_department(db, data,user)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    
@router.get("/", response_model= List[DepartmentRead])
def list_departments(db: Session = Depends(get_db)):
    return DepartmentService.list_departments(db)

@router.get("/{department_id}", response_model= DepartmentRead)
def get_departments_by_id(department_id: int, db: Session = Depends(get_db),user = Depends(require_admin)):
    try:
        return DepartmentService.get_department_by_id(db, department_id, user) 
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))