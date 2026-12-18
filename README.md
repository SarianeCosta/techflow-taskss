# TechFlow Tasks – Sistema de Gerenciamento de Tarefas Ágil

![CI](https://github.com/SarianeCosta/techflow-taskss/actions/workflows/ci.yml/badge.svg)

## 📌 Visão Geral
O **TechFlow Tasks** é um sistema web simples de gerenciamento de tarefas, desenvolvido como parte de um projeto acadêmico da disciplina de **Engenharia de Software**.  
O objetivo é aplicar, de forma prática, conceitos de metodologias ágeis, versionamento com GitHub, controle de qualidade e gestão de mudanças.

O projeto simula um cenário real de desenvolvimento para uma startup do setor de logística, permitindo acompanhar tarefas, priorizar demandas críticas e monitorar o progresso da equipe em tempo real.

---

## 🎯 Objetivo do Projeto
- Aplicar conceitos fundamentais de Engenharia de Software  
- Utilizar metodologia ágil (Kanban)  
- Organizar o fluxo de trabalho com GitHub Projects  
- Implementar um sistema funcional básico de gerenciamento de tarefas  
- Configurar testes automatizados e integração contínua  
- Simular e documentar uma mudança de escopo  

---

## 📐 Escopo Inicial
- Cadastro de tarefas  
- Listagem de tarefas  
- Atualização de tarefas  
- Exclusão de tarefas  
- Organização do projeto em estrutura padrão  
- Implementação de testes automatizados  

---

## 🔄 Metodologia Utilizada
Foi utilizada a metodologia **Kanban**, por meio do **GitHub Projects**, com as seguintes colunas:
- **To Do** (A Fazer)  
- **In Progress** (Em Progresso)  
- **Done** (Concluído)  

Essa abordagem permitiu melhor visualização do andamento do projeto, priorização de tarefas e acompanhamento contínuo da evolução do sistema.

Cada entrega pequena virou um card no quadro e um commit semântico no repositório
(`feat:`, `test:`, `ci:`, `docs:`, `build:`, `chore:`), o que liga o planejamento ao histórico do código.

---

## 🗂 Estrutura do Projeto
```
techflow-taskss/
├── .github/workflows/ci.yml   # Pipeline de integração contínua (GitHub Actions)
├── docs/
│   ├── README.md              # Índice da documentação
│   └── uml.md                 # Diagramas UML (casos de uso e classes)
├── src/
│   ├── app.py                 # Aplicação web Flask (páginas + API REST)
│   ├── tasks.py               # Regras de negócio e CRUD das tarefas
│   └── templates/index.html   # Interface do quadro de tarefas
├── tests/
│   ├── test_app.py            # Testes da API e da página
│   ├── test_tasks.py          # Testes unitários do CRUD e validações
│   └── test_prioridade.py     # Testes da mudança de escopo (prioridade)
├── .flake8                    # Regras de qualidade de código
├── pytest.ini                 # Configuração dos testes
└── requirements.txt           # Dependências
```

---

## 🛠 Tecnologias
- **Python 3.12** e **Flask** (sistema web)
- **pytest** (testes automatizados)
- **flake8** (análise estática / qualidade de código)
- **GitHub Actions** (integração contínua)
- **GitHub Projects** (quadro Kanban)

---

## ▶️ Como Executar
```bash
# 1. Clonar o repositório
git clone https://github.com/SarianeCosta/techflow-taskss.git
cd techflow-taskss

# 2. (Opcional) criar ambiente virtual
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# 3. Instalar dependências
pip install -r requirements.txt

# 4. Iniciar o sistema
python -m src.app
```
Acesse **http://localhost:5000**. As tarefas ficam salvas no arquivo `tarefas.json`.

### API REST
| Método | Rota | Ação |
|---|---|---|
| GET | `/api/tarefas?status=&prioridade=` | Lista tarefas (filtros opcionais) |
| POST | `/api/tarefas` | Cria tarefa `{"titulo", "descricao", "prioridade"}` |
| GET | `/api/tarefas/<id>` | Busca uma tarefa |
| PUT | `/api/tarefas/<id>` | Atualiza `titulo`, `descricao`, `status` e/ou `prioridade` |
| DELETE | `/api/tarefas/<id>` | Exclui tarefa |

Status válidos: `A Fazer`, `Em Progresso`, `Concluído`. Prioridades: `Alta`, `Média`, `Baixa`.

---

## ✅ Testes e Controle de Qualidade
```bash
pytest -v          # executa os testes automatizados
flake8 src tests   # verifica padrões de código (PEP 8)
```
Os testes cobrem o CRUD completo, a **validação de entradas** (título vazio ou maior que 100 caracteres,
status e prioridade inválidos), a persistência em arquivo, a API REST e a nova regra de prioridade.

O workflow `.github/workflows/ci.yml` roda automaticamente a cada *push* e *pull request* na `main`:
1. instala o Python e as dependências;
2. valida a qualidade do código com **flake8**;
3. executa os testes com **pytest**.

Se alguma etapa falhar, o commit fica marcado com ❌ na aba **Actions**, impedindo que um erro passe despercebido.

---

## 🔀 Gestão de Mudanças – Mudança de Escopo

### O que mudou
Foi incluída a funcionalidade de **prioridade das tarefas** (Alta, Média, Baixa), que não fazia parte do escopo inicial:
- toda tarefa passa a ter uma prioridade (padrão: Média);
- a lista e o quadro mostram primeiro as tarefas de prioridade **Alta**;
- é possível **filtrar** tarefas por prioridade na interface e na API;
- cada cartão exibe uma etiqueta colorida com a prioridade.

### Justificativa
Durante a validação com o cliente (startup de logística), foi identificado que a equipe precisava
**identificar rapidamente as entregas críticas** — por exemplo, cargas atrasadas ou com prazo no mesmo dia.
Sem prioridade, todas as tarefas apareciam com o mesmo peso, o que contrariava um dos objetivos do cliente:
*priorizar tarefas críticas*.

### Como a mudança foi gerenciada
1. Criado o card **#15 – Mudança de escopo: prioridade das tarefas** no Kanban (coluna *To Do*), com a justificativa do cliente.
2. Durante a implementação, a issue recebeu comentário de planejamento e os commits a referenciaram (`refs #15`);
   o commit dos testes fechou a issue (`Closes #15`) e a automação do GitHub Projects moveu o card para *Done*.
3. A mudança foi feita em commits pequenos e identificados com `feat(escopo)` e `test(escopo)`.
4. O valor padrão "Média" manteve a compatibilidade com o código e os testes já existentes,
   e o pipeline de CI confirmou que nada do escopo inicial quebrou.

---

## 📚 Documentação
Diagramas UML (casos de uso e classes) em [`docs/uml.md`](docs/uml.md).
