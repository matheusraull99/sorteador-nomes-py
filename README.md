# Sorteador de Nomes

> 🟢 Júnior — Embaralha nomes ou divide em grupos aleatórios

## Diagrama

```mermaid
flowchart TD
    A([Início]) --> B[Ler lista de nomes]
    B --> C{Modo}
    C -->|Ordem aleatória| D[random.shuffle]
    C -->|Dividir grupos| E[shuffle + split]
    D --> F[Exibir ordem]
    E --> G[Exibir grupos]
    F & G --> H{Repetir?}
    H -->|Sim| B
    H -->|Não| I([Fim])
```

## Tecnologias

- Python 3.11+
- random (stdlib)

## Como usar

```bash
python main.py
```

## Estrutura

```
sorteador-nomes-py/
└── main.py
```
