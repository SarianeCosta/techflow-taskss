"""Testes da mudança de escopo: prioridade das tarefas."""

import pytest

from src.tasks import RepositorioTarefas, TarefaInvalidaError


@pytest.fixture
def repo():
    return RepositorioTarefas()


def test_prioridade_padrao_e_media(repo):
    assert repo.criar("Tarefa").prioridade == "Média"


def test_prioridade_invalida_e_rejeitada(repo):
    with pytest.raises(TarefaInvalidaError):
        repo.criar("Tarefa", prioridade="Urgentíssima")


def test_lista_ordenada_da_maior_para_menor_prioridade(repo):
    repo.criar("Baixa", prioridade="Baixa")
    repo.criar("Alta", prioridade="Alta")
    repo.criar("Média", prioridade="Média")
    assert [t.titulo for t in repo.listar()] == ["Alta", "Média", "Baixa"]


def test_filtrar_por_prioridade(repo):
    repo.criar("Entrega atrasada", prioridade="Alta")
    repo.criar("Atualizar planilha", prioridade="Baixa")
    criticas = repo.listar(prioridade="Alta")
    assert [t.titulo for t in criticas] == ["Entrega atrasada"]


def test_alterar_prioridade(repo):
    repo.criar("Tarefa")
    assert repo.atualizar(1, prioridade="Alta").prioridade == "Alta"
