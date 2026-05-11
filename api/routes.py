from fastapi import APIRouter, HTTPException

from schemas.aluno_schema import AlunoCreate
from schemas.curso_schema import CursoCreate, AtualizarPreco

from services.aluno_service import (
    criar_aluno,
    listar_alunos
)

from services.curso_service import (
    criar_curso,
    listar_cursos,
    buscar_curso,
    atualizar_preco
)

router = APIRouter()


@router.post("/alunos")
def criar_aluno_route(aluno: AlunoCreate):
    return criar_aluno(aluno.nome, aluno.email)


@router.get("/alunos")
def listar_alunos_route():
    return listar_alunos()


@router.post("/cursos")
def criar_curso_route(curso: CursoCreate):
    return criar_curso(
        curso.codigo,
        curso.titulo,
        curso.preco,
        curso.tipo,
        curso.desconto_percentual
    )


@router.get("/cursos")
def listar_cursos_route():
    return listar_cursos()


@router.get("/cursos/{codigo}")
def buscar_curso_route(codigo: int):
    curso = buscar_curso(codigo)

    if not curso:
        raise HTTPException(
            status_code=404,
            detail="Curso não encontrado"
        )

    return curso


@router.put("/cursos/{codigo}/preco")
def atualizar_preco_route(
    codigo: int,
    dados: AtualizarPreco
):
    curso = atualizar_preco(codigo, dados.novo_preco)

    if not curso:
        raise HTTPException(
            status_code=404,
            detail="Curso não encontrado"
        )

    return {
        "alterou": True,
        "novo_preco": curso.preco
    }


@router.get("/cursos/{codigo}/preco-final")
def preco_final_route(codigo: int):
    curso = buscar_curso(codigo)

    if not curso:
        raise HTTPException(
            status_code=404,
            detail="Curso não encontrado"
        )

    return {
        "codigo": curso.codigo,
        "titulo": curso.titulo,
        "preco_original": curso.preco,
        "preco_final": curso.preco_final()
    }
