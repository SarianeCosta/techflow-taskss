# Diagramas UML – TechFlow Tasks

Os diagramas abaixo são escritos em [Mermaid](https://mermaid.js.org/) e o GitHub os desenha automaticamente.
Versões em imagem estão no documento da parte teórica do trabalho.

## Diagrama de Casos de Uso

> O Mermaid não tem um tipo próprio para casos de uso; por isso os atores aparecem como retângulos
> e os casos de uso como elipses, dentro da fronteira do sistema.

```mermaid
flowchart LR
    membro["👤 Membro da equipe"]
    gestor["👤 Gestor do projeto"]
    ci["⚙️ GitHub Actions"]

    subgraph sistema["Sistema TechFlow Tasks"]
        uc1([Cadastrar tarefa])
        uc2([Listar tarefas no quadro])
        uc3([Atualizar tarefa])
        uc4([Mover tarefa entre colunas])
        uc5([Excluir tarefa])
        uc6([Definir prioridade da tarefa])
        uc7([Filtrar tarefas por prioridade])
        uc8([Acompanhar resumo por status])
        uc9([Validar entrada dos dados])
    end
    uc10([Executar testes e análise de código])

    membro --- uc1
    membro --- uc2
    membro --- uc3
    membro --- uc4
    membro --- uc6
    gestor --- uc5
    gestor --- uc7
    gestor --- uc8
    gestor -. herda .-> membro
    uc1 -. include .-> uc9
    uc3 -. include .-> uc9
    uc6 -. extend .-> uc1
    ci --- uc10
```

## Diagrama de Classes

```mermaid
classDiagram
    class Tarefa {
        +int id
        +str titulo
        +str descricao
        +str status
        +str prioridade
        +str criada_em
        +to_dict() dict
    }
    class RepositorioTarefas {
        +str caminho
        -dict _tarefas
        -int _proximo_id
        +criar(titulo, descricao, prioridade) Tarefa
        +listar(status, prioridade) list~Tarefa~
        +obter(tarefa_id) Tarefa
        +atualizar(tarefa_id, **campos) Tarefa
        +excluir(tarefa_id) None
        +resumo() dict
        -_carregar() None
        -_salvar() None
    }
    class AplicacaoFlask {
        <<app.py>>
        +create_app(caminho_dados) Flask
        +index()
        +listar()
        +criar()
        +obter()
        +atualizar()
        +excluir()
    }
    class TarefaInvalidaError {
        <<exception>>
    }
    class TarefaNaoEncontradaError {
        <<exception>>
    }
    AplicacaoFlask --> RepositorioTarefas : usa
    RepositorioTarefas "1" o-- "0..*" Tarefa : gerencia
    RepositorioTarefas ..> TarefaInvalidaError : lança
    RepositorioTarefas ..> TarefaNaoEncontradaError : lança
    TarefaInvalidaError --|> ValueError
    TarefaNaoEncontradaError --|> KeyError
```
