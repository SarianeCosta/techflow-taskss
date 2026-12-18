"""Regras de negócio e armazenamento das tarefas do TechFlow Tasks.

Este módulo não depende do Flask: ele pode ser testado isoladamente,
o que facilita os testes automatizados executados no GitHub Actions.
"""

import json
import os
from dataclasses import asdict, dataclass, field
from datetime import datetime

# Status possíveis de uma tarefa (mesmas colunas do quadro Kanban).
STATUS_VALIDOS = ("A Fazer", "Em Progresso", "Concluído")

TITULO_MAX = 100


class TarefaInvalidaError(ValueError):
    """Erro lançado quando os dados de uma tarefa não passam na validação."""


class TarefaNaoEncontradaError(KeyError):
    """Erro lançado quando não existe tarefa com o id informado."""


@dataclass
class Tarefa:
    """Representa uma tarefa do quadro."""

    id: int
    titulo: str
    descricao: str = ""
    status: str = "A Fazer"
    criada_em: str = field(
        default_factory=lambda: datetime.now().isoformat(timespec="seconds")
    )

    def to_dict(self):
        """Converte a tarefa em dicionário (usado na API e no JSON)."""
        return asdict(self)


def validar_titulo(titulo):
    """Garante que o título é um texto não vazio de até 100 caracteres."""
    if not isinstance(titulo, str) or not titulo.strip():
        raise TarefaInvalidaError("O título é obrigatório.")
    titulo = titulo.strip()
    if len(titulo) > TITULO_MAX:
        raise TarefaInvalidaError(
            f"O título deve ter no máximo {TITULO_MAX} caracteres."
        )
    return titulo


def validar_status(status):
    """Garante que o status é uma das colunas do Kanban."""
    if status not in STATUS_VALIDOS:
        raise TarefaInvalidaError(
            "Status inválido. Use: " + ", ".join(STATUS_VALIDOS)
        )
    return status


class RepositorioTarefas:
    """CRUD de tarefas, com persistência opcional em arquivo JSON.

    Se ``caminho`` for None, as tarefas ficam só em memória
    (útil nos testes).
    """

    def __init__(self, caminho=None):
        self.caminho = caminho
        self._tarefas = {}
        self._proximo_id = 1
        self._carregar()

    # ---------- persistência ----------

    def _carregar(self):
        """Lê as tarefas do arquivo JSON, se ele existir."""
        if not self.caminho or not os.path.exists(self.caminho):
            return
        with open(self.caminho, encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
        for item in dados:
            tarefa = Tarefa(**item)
            self._tarefas[tarefa.id] = tarefa
        if self._tarefas:
            self._proximo_id = max(self._tarefas) + 1

    def _salvar(self):
        """Grava todas as tarefas no arquivo JSON."""
        if not self.caminho:
            return
        with open(self.caminho, "w", encoding="utf-8") as arquivo:
            json.dump(
                [t.to_dict() for t in self._tarefas.values()],
                arquivo,
                ensure_ascii=False,
                indent=2,
            )

    # ---------- CRUD ----------

    def criar(self, titulo, descricao=""):
        """Create: cadastra uma nova tarefa na coluna 'A Fazer'."""
        tarefa = Tarefa(
            id=self._proximo_id,
            titulo=validar_titulo(titulo),
            descricao=(descricao or "").strip(),
        )
        self._tarefas[tarefa.id] = tarefa
        self._proximo_id += 1
        self._salvar()
        return tarefa

    def listar(self, status=None):
        """Read: lista as tarefas em ordem de criação (filtro opcional por status)."""
        tarefas = list(self._tarefas.values())
        if status:
            validar_status(status)
            tarefas = [t for t in tarefas if t.status == status]
        return sorted(tarefas, key=lambda t: t.id)

    def obter(self, tarefa_id):
        """Read: busca uma tarefa pelo id."""
        try:
            return self._tarefas[tarefa_id]
        except KeyError:
            raise TarefaNaoEncontradaError(tarefa_id) from None

    def atualizar(self, tarefa_id, **campos):
        """Update: altera título, descrição e/ou status."""
        tarefa = self.obter(tarefa_id)
        if "titulo" in campos:
            tarefa.titulo = validar_titulo(campos["titulo"])
        if "descricao" in campos:
            tarefa.descricao = (campos["descricao"] or "").strip()
        if "status" in campos:
            tarefa.status = validar_status(campos["status"])
        self._salvar()
        return tarefa

    def excluir(self, tarefa_id):
        """Delete: remove a tarefa."""
        self.obter(tarefa_id)
        del self._tarefas[tarefa_id]
        self._salvar()

    def resumo(self):
        """Quantidade de tarefas por status (monitorar o desempenho)."""
        contagem = {status: 0 for status in STATUS_VALIDOS}
        for tarefa in self._tarefas.values():
            contagem[tarefa.status] += 1
        return contagem
