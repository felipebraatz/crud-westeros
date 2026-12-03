from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_listar_personagens():
    resposta = client.get("/personagens")

    assert resposta.status_code == 200
    assert isinstance(resposta.json(), list)

def test_listar_casas():
    resposta = client.get("/casas")

    assert resposta.status_code == 200
    assert isinstance(resposta.json(), list)

def test_personagem_inexistente():
    resposta = client.get("/personagens/99999")

    assert resposta.status_code == 404

def test_criar_casa():
    resposta = client.post("/casas", json={
        "nome": "Stark",
        "lema": "O inverno esta chegando",
        "regiao": "Norte"
    })

    assert resposta.status_code == 201
    assert resposta.json()["nome"] == "Stark"

def test_criar_personagem():
    resposta = client.post("/personagens", json={
        "nome": "Jon Snow",
        "casa_id": 1,
        "idade": 25,
        "vivo": True
    })

    assert resposta.status_code == 201
    assert resposta.json()["nome"] == "Jon Snow"
    assert resposta.json()["casa_id"] == 1

def test_criar_personagem_idade_negativa():
    resposta = client.post("/personagens", json={
        "nome": "Tyrion Lannister",
        "idade": -5
    })

    assert resposta.status_code == 422

def test_criar_personagem_casa_inexistente():
    resposta = client.post("/personagens", json={
        "nome": "Arya Stark",
        "casa_id": 99999
    })

    assert resposta.status_code == 400

def test_atualizar_personagem():
    criado = client.post("/personagens", json={
        "nome": "Personagem para atualizar"
    })

    personagem_id = criado.json()["id"]

    resposta = client.put(f"/personagens/{personagem_id}", json={
        "nome": "Jon Snow",
        "idade": 30,
        "vivo": True
    })

    assert resposta.status_code == 200
    assert resposta.json()["idade"] == 30

def test_deletar_personagem():
    criado = client.post("/personagens", json={
        "nome": "Personagem para deletar"
    })

    personagem_id = criado.json()["id"]

    resposta = client.delete(f"/personagens/{personagem_id}")
    assert resposta.status_code == 200

    busca = client.get(f"/personagens/{personagem_id}")
    assert busca.status_code == 404