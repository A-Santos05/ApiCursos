from pydantic import BaseModel, EmailStr


class AlunoCreate(BaseModel):
    nome: str
    email: EmailStr
