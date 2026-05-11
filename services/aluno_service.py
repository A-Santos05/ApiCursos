from domain.aluno import Aluno
from repositories.db import alunos_db


def criar_aluno(nome: str, email: str):
    aluno = Aluno(nome, email)
    alunos_db.append(aluno)
    return aluno


def listar_alunos():
    return alunos_db
