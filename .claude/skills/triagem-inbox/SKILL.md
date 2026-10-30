---
name: triagem-inbox
description: Triagem dos arquivos brutos em inbox/ da Beekeeper. Use quando Jonas colocar export, briefing, print, planilha de orçamentos/vendas ou transcrição no inbox e pedir triagem, registro de fonte ou "o que chegou". Classifica por cliente, detecta dado pessoal (LGPD) e documento sensível, resume exports do Meta e propõe destino e linha de fontes.md.
---

# Triagem do inbox

## Entradas
- Arquivos em `inbox/` com nome `<slug>_<tipo>_<AAAA-MM-DD>.<ext>`.
- Tipos aceitos: `export-meta`, `export-google`, `export-ga4`, `export-gsc`, `briefing`, `criativo`, `print`, `roteiro`, `relatorio`, `transcricao`, `audio`, `video`, `planilha`, `orcamentos`, `vendas`, `outro`.

## Procedimento
1. **Visão geral sem abrir conteúdo:** `py -3 scripts/bk.py triagem`. Só lê nomes de arquivo. Mostra cliente, tipo, data e problemas de nome.
2. Arquivo com nome fora do padrão: **não abrir**. Pedir ao Jonas para renomear (dizer qual nome sugerido, se o cliente for óbvio pelo nome).
3. Arquivo com alerta de documento sensível (contrato, financeiro, credencial, documento pessoal): **não abrir**. Avisar Jonas: isso não fica no workspace.
4. **Um cliente por vez:** `py -3 scripts/bk.py triagem --cliente <slug>`. Só agora o conteúdo é aberto, e só desse cliente.
5. Alerta LGPD: não copiar nome, telefone, CPF ou e-mail para lugar nenhum. Se o dado for útil (ex.: planilha de vendas), consolidar só contagens e valores, com Lead-001, Lead-002.
6. Export do Meta: conferir o resumo (nível, período, erros). Erro de período sobreposto, conflito ou decimal ambíguo vai para "dados que faltam" da análise; não corrigir no olho.
7. Para cada arquivo válido, propor:
   - linha para `knowledge/clients/<slug>/fontes.md` (o script imprime a linha base: completar descrição e período);
   - destino do conteúdo (cadastro, campanhas, kpis, relatório);
   - fatos novos com status `a validar` e conflitos para `memory/OPEN_QUESTIONS.md`.
8. Gravar as linhas em `fontes.md` (arquivo novo de linha não é sensível). Fatos que mudam algo `confirmado` só com aprovação.
9. Os brutos ficam no `inbox/` (não versionado). Exclusão é do Jonas.

## Saída
Tabela: arquivo · cliente · tipo · destino · alertas. Depois, a lista do que foi gravado e do que espera decisão.

## Erros comuns
- Abrir arquivo de dois clientes na mesma tarefa: proibido. Faça um cliente, termine, depois o outro em tarefa separada.
- Tratar célula vazia como zero: o parser já devolve "não disponível". Manter assim.
- Copiar número de export para o cadastro como `confirmado`: export é evidência, status `histórico` com data do export.
