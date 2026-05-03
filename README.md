# Controle de Níveis de Água

Atividade da Agenda 11 — Desenvolvimento de Sistemas I (ETEC)

## O que faz

Exibe no terminal a situação de um reservatório de água com cores diferentes para cada nível de alerta.

| Nível | Situação | Cor |
|-------|----------|-----|
| 1 | Muito baixo (crítico) | Vermelho |
| 2 | Baixo | Amarelo |
| 3 | Médio | Verde |
| 4 | Alto | Ciano |
| 5 | Muito alto (alerta) | Azul |

## Como rodar

1. Instale a dependência:
```
pip install colorama
```

2. Execute o programa:
```
python guilhermeFeles_Ag11_DSI.py
```

## Como simular outro nível

Na linha 12 do arquivo, troque o número:
```python
nivel_atual = 4  # altere para 1, 2, 3, 4 ou 5
```
