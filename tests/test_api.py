from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_criar_aluno():
    response = client.post(
        "/alunos",
        json={
            "nome": "Artur",
            "email": "artur@email.com"
        }
    )

    assert response.status_code == 200


def test_criar_curso():
    response = client.post(
        "/cursos",
        json={
            "codigo": 1,
            "titulo": "Python",
            "preco": 100,
            "tipo": 2,
            "desconto_percentual": 10
        }
    )

    assert response.status_code == 200


def test_preco_final():
    response = client.get("/cursos/1/preco-final")

    assert response.status_code == 200

    dados = response.json()

    assert dados["preco_final"] == 90
