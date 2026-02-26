from pydantic import BaseModel, EmailStr, Field, validator
from typing import Optional, List
from datetime import date

#schema de base

class StudentBase(BaseModel) :
    name : str = Field(..., min_length=2,  max_length=100)
    email : EmailStr
    birth_date : date
    departement : str


#Pour la création (sans ID)

class StudentCreate(StudentBase) :
    password : str = Field(..., min_length=8)

    @validator('password')
    def password_strength(cls, v):
        if not any(char.isupper() for char in v):
            raise ValueError('Le mot de passe doit contenir une majuscule')
        if not any(char.isdigit() for char in v):
            raise ValueError("Le mot de passe doit contenir au moins un chiffre")
        return v
    
# Pour la mise à jour (tout les champs optionnels)

class StudentUpdate(BaseModel):
    name : Optional[str] = Field(None, min_length = 2, max_length = 100)
    email : Optional[str] = None
    departement : Optional[str] = None


# Pour les réponses (avec ID, sans password)

class Student(StudentBase) : 
    id : int 
    created_at : date
    gpa : Optional[float] = None

class Config :
    from_attributes = True   # Permet de créer depuis ORM

#Avec relations