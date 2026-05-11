from pydantic import BaseModel


class CursoCreate(BaseModel):
    codigo: int
    titulo: str
    preco: float
    tipo: int
    desconto_percentual: float = 0


class AtualizarPreco(BaseModel):
    novo_preco: float
