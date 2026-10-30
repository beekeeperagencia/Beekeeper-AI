---
name: checagem-isolamento
description: Verifica se alguma sessão do Claude Code tocou pastas de mais de um cliente, usando o log do hook de isolamento (logs/isolamento.jsonl). Use ao fim de tarefa de cliente, em auditoria periódica, antes de entregar material de cliente do grupo de proteção veicular, ou quando houver suspeita de mistura de dados entre concorrentes.
---

# Checagem de isolamento

## Como funciona
O hook `scripts/hooks/registro_isolamento.py` grava cada acesso a `knowledge/clients/<slug>/` ou `reports/<slug>/` (Read, Edit, Write, Grep, Glob, shell) em `logs/isolamento.jsonl`, com a sessão. Slug `*` = busca na pasta inteira de clientes (equivale a ler todos).

## Procedimento
1. Geral: `py -3 scripts/bk.py isolamento`. Lista sessões com mais de um cliente.
   - **GRAVE:** dois clientes do grupo de concorrentes (lido do `CLAUDE.md`) ou acesso `*`.
   - **ATENÇÃO:** dois clientes fora do grupo.
2. Uma sessão: `py -3 scripts/bk.py isolamento --sessao <id>`.
3. Para cada achado, verificar se o material entregue naquela sessão contém dado, número, criativo ou roteiro do outro cliente.
4. Registrar o resultado:
   - sem contaminação: nota curta no relatório da checagem;
   - com contaminação ou dúvida: avisar Jonas na hora e registrar em `memory/OPEN_QUESTIONS.md` (o material não sai).

## Limites honestos
- O log mostra o que foi **acessado**, não o que foi **usado**. Acesso não é prova de vazamento, mas acesso a concorrente em tarefa de cliente já é violação de regra.
- Sessões de manutenção da base (sem cliente) podem tocar vários clientes legitimamente; julgar pelo propósito da sessão.
- O hook não vê leitura feita por script Python que abra arquivos sozinho.
- O log fica em `logs/` (não versionado). Apagar o log é decisão do Jonas.
