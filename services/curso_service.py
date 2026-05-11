from domain.curso import Curso
from repositories.db import cursos_db


def criar_curso(
    codigo: int,
    titulo: str,
    preco: float,
    tipo: int,
    desconto_percentual: float = 0
):
    curso = Curso(
        codigo,
        titulo,
        preco,
        tipo,
        desconto_percentual
    )

    cursos_db.append(curso)
    return curso


def listar_cursos():
    return cursos_db


def buscar_curso(codigo: int):
    for curso in cursos_db:
        if curso.codigo == codigo:
            return curso

    return None


def atualizar_preco(codigo: int, novo_preco: float):
    curso = buscar_curso(codigo)

    if not curso:
        return None

    curso.preco = novo_preco

    return curso
