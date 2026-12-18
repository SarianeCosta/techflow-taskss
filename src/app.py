"""Aplicação web (Flask) do TechFlow Tasks.

Oferece:
- uma página HTML com o quadro de tarefas (rota "/");
- uma API REST com o CRUD completo (rotas "/api/tarefas").

Para executar:  python -m src.app   (acesse http://localhost:5000)
"""

import os

from flask import Flask, jsonify, redirect, render_template, request, url_for

from src.tasks import (
    PRIORIDADES,
    STATUS_VALIDOS,
    RepositorioTarefas,
    TarefaInvalidaError,
    TarefaNaoEncontradaError,
)


def create_app(caminho_dados=None):
    """Cria a aplicação. ``caminho_dados`` é o arquivo JSON das tarefas."""
    app = Flask(__name__)
    repo = RepositorioTarefas(caminho_dados)
    app.config["REPO"] = repo

    # ---------- tratamento de erros da API ----------

    @app.errorhandler(TarefaInvalidaError)
    def erro_validacao(erro):
        return jsonify({"erro": str(erro)}), 400

    @app.errorhandler(TarefaNaoEncontradaError)
    def erro_nao_encontrada(erro):
        return jsonify({"erro": "Tarefa não encontrada."}), 404

    # ---------- interface web ----------

    @app.get("/")
    def index():
        """Mostra o quadro Kanban com o formulário de nova tarefa."""
        filtro = request.args.get("prioridade") or None
        colunas = {s: repo.listar(status=s, prioridade=filtro)
                   for s in STATUS_VALIDOS}
        return render_template(
            "index.html",
            colunas=colunas,
            prioridades=list(PRIORIDADES),
            status_validos=STATUS_VALIDOS,
            filtro=filtro,
            resumo=repo.resumo(),
        )

    @app.post("/tarefas")
    def criar_pelo_formulario():
        repo.criar(
            request.form.get("titulo", ""),
            request.form.get("descricao", ""),
            request.form.get("prioridade", "Média"),
        )
        return redirect(url_for("index"))

    @app.post("/tarefas/<int:tarefa_id>/status")
    def mover_pelo_formulario(tarefa_id):
        repo.atualizar(tarefa_id, status=request.form.get("status"))
        return redirect(url_for("index"))

    @app.post("/tarefas/<int:tarefa_id>/excluir")
    def excluir_pelo_formulario(tarefa_id):
        repo.excluir(tarefa_id)
        return redirect(url_for("index"))

    # ---------- API REST (CRUD) ----------

    @app.get("/api/tarefas")
    def listar():
        tarefas = repo.listar(
            status=request.args.get("status"),
            prioridade=request.args.get("prioridade"),
        )
        return jsonify([t.to_dict() for t in tarefas])

    @app.post("/api/tarefas")
    def criar():
        dados = request.get_json(silent=True) or {}
        tarefa = repo.criar(
            dados.get("titulo", ""),
            dados.get("descricao", ""),
            dados.get("prioridade", "Média"),
        )
        return jsonify(tarefa.to_dict()), 201

    @app.get("/api/tarefas/<int:tarefa_id>")
    def obter(tarefa_id):
        return jsonify(repo.obter(tarefa_id).to_dict())

    @app.put("/api/tarefas/<int:tarefa_id>")
    def atualizar(tarefa_id):
        dados = request.get_json(silent=True) or {}
        permitidos = {"titulo", "descricao", "status", "prioridade"}
        campos = {k: v for k, v in dados.items() if k in permitidos}
        return jsonify(repo.atualizar(tarefa_id, **campos).to_dict())

    @app.delete("/api/tarefas/<int:tarefa_id>")
    def excluir(tarefa_id):
        repo.excluir(tarefa_id)
        return "", 204

    return app


if __name__ == "__main__":
    caminho = os.environ.get("TAREFAS_ARQUIVO", "tarefas.json")
    create_app(caminho).run(debug=True)
