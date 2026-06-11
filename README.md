# Dashboard Unificado - Hub de Projectos

Dashboard central para todos os projectos pessoais. Lanca cada app com um clique e mostra estatisticas rapidas.

## Stack

- **Framework:** Flet (UI desktop)
- **Linguagem:** Python

## Funcionalidades

- Grid de cards com todos os 9 projectos funcionais
- Botao de lancamento para cada projecto (abre terminal proprio)
- Estatisticas: total de projectos, por tipo, por linguagem
- Filtro por tipo (web, desktop, utility, mobile)
- Tema escuro consistente com os restantes projectos

## Instalacao

```bash
pip install -r requirements.txt
```

## Executar

```bash
python app.py
```

## Estrutura

| Ficheiro | Descricao |
|----------|-----------|
| `app.py` | UI principal do dashboard |
| `config.py` | Cores, definicoes dos projectos |
