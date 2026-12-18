"""Testes unitários das regras de negócio (src/tasks.py)."""

import pytest

from src.tasks import (
    RepositorioTarefas,
    TarefaInvalidaError,
    TarefaNaoEncontradaError,
)


@pytest.fixture
def repo():
    """Repositório só em memória, novo a cada teste."""
    return RepositorioTarefas()


def test_criar_tarefa_comeca_em_a_fazer(repo):
    tarefa = repo.criar("Configurar CI", "Pipeline no GitHub Actions")
    assert tarefa.id == 1
    assert tarefa.status == "A Fazer"
    assert tarefa.descricao == "Pipeline no GitHub Actions"


def test_titulo_e_aparado(repo):
    assert repo.criar("   Revisar código   ").titulo == "Revisar código"


@pytest.mark.parametrize("titulo", ["", "   ", None, 123])
def test_titulo_invalido_e_rejeitado(repo, titulo):
    with pytest.raises(TarefaInvalidaError):
        repo.criar(titulo)


def test_titulo_muito_longo_e_rejeitado(repo):
    with pytest.raises(TarefaInvalidaError):
        repo.criar("x" * 101)


def test_listar_e_obter(repo):
    repo.criar("A")
    repo.criar("B")
    assert [t.titulo for t in repo.listar()] == ["A", "B"]
    assert repo.obter(2).titulo == "B"


def test_atualizar_status(repo):
    repo.criar("Tarefa")
    assert repo.atualizar(1, status="Em Progresso").status == "Em Progresso"


def test_status_invalido_e_rejeitado(repo):
    repo.criar("Tarefa")
    with pytest.raises(TarefaInvalidaError):
        repo.atualizar(1, status="Arquivada")


def test_excluir(repo):
    repo.criar("Tarefa")
    repo.excluir(1)
    with pytest.raises(TarefaNaoEncontradaError):
        repo.obter(1)


def test_excluir_inexistente(repo):
    with pytest.raises(TarefaNaoEncontradaError):
        repo.excluir(99)


def test_resumo_por_status(repo):
    repo.criar("A")
    repo.criar("B")
    repo.atualizar(2, status="Concluído")
    assert repo.resumo() == {"A Fazer": 1, "Em Progresso": 0, "Concluído": 1}


def test_persistencia_em_arquivo(tmp_path):
    arquivo = tmp_path / "tarefas.json"
    RepositorioTarefas(str(arquivo)).criar("Persistida")
    recarregado = RepositorioTarefas(str(arquivo))
    assert recarregado.obter(1).titulo == "Persistida"
    assert recarregado.criar("Nova").id == 2
