from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.schemas.students import Student, StudentCreate, StudentUpdate
from app.crud import student as crud_student

router = APIRouter()

@router.get("/", response_model = List[Student])
def get_Students(
    skip : int,
    limit : int = 100,
    db : Session = Depends(get_db)
) :
    """Récupérer tous les étudiants"""
    student = crud_student.get_students(db, skip = skip, limit = limit)
    return student

@router.post("/", response_model = Student, status_code = 201)
def create_student(
    student : StudentCreate,
    db : Session = Depends(get_db)
)   : 
    """Créer un nouvel étudiants"""
    return crud_student.creat_student(db = db, student = student)

@router.get("/{student_id}", response_model=Student)
def get_student(
    student_id : int,
    db : Session = Depends(get_db)

) :
    """Récupéré un étudiant pas ID"""
    student = crud_student.get_student(db, student_id = student)
    if not student :
        raise HTTPException(status_code = 404, detail= " étudiant non trouvé ")
    return student

@router.put("/{student_id}", response_model = Student)
def get_student(
    student_id : int,
    student =StudentUpdate,
    db : Session = Depends(get_db)
) : 
    """Mettre à jour un étudiant"""
    updated = crud_student.update_student(
        db, student_id = student_id, student = student
    )
    if not updated :
        raise HTTPException(status_code= 404, detail= "étudiants non trouvé")
    return updated 

@router.delete("/{student_id}", status_code= 204 )
def delete_student(
    student_id : int,
    db : Session = Depends(get_db)
)   :
    """Supprimer un étudiant """
    delete = crud_student.delete_student(db, student_id = student_id)
    if not delete:
        raise HTTPException(status_code= 404, detail="étudiant non trouvé")
    return None
