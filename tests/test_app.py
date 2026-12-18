"""Testes da API REST e da página web (src/app.py)."""

import pytest

from src.app import create_app


@pytest.fixture
def client():
    """Cliente de teste do Flask, com dados só em memória."""
    app = create_app()
    app.config["TESTING"] = True
    return app.test_client()


def test_pagina_inicial_carrega(client):
    resposta = client.get("/")
    assert resposta.status_code == 200
    assert "TechFlow Tasks" in resposta.get_data(as_text=True)


def test_crud_completo_pela_api(client):
    # Create
    r = client.post("/api/tarefas", json={"titulo": "Rota de entrega"})
    assert r.status_code == 201
    tarefa_id = r.get_json()["id"]
    # Read
    assert client.get(f"/api/tarefas/{tarefa_id}").status_code == 200
    assert len(client.get("/api/tarefas").get_json()) == 1
    # Update
    r = client.put(f"/api/tarefas/{tarefa_id}", json={"status": "Concluído"})
    assert r.get_json()["status"] == "Concluído"
    # Delete
    assert client.delete(f"/api/tarefas/{tarefa_id}").status_code == 204
    assert client.get(f"/api/tarefas/{tarefa_id}").status_code == 404


def test_api_valida_entrada(client):
    r = client.post("/api/tarefas", json={"titulo": ""})
    assert r.status_code == 400
    assert "erro" in r.get_json()


def test_formulario_cria_tarefa(client):
    r = client.post("/tarefas", data={"titulo": "Via formulário"},
                    follow_redirects=True)
    assert "Via formulário" in r.get_data(as_text=True)
