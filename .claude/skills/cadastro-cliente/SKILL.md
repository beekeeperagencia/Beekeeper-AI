---
name: cadastro-cliente
description: Cadastro de cliente novo ou atualização de cadastro existente na base da Beekeeper (knowledge/clients/<slug>/). Use quando entrar cliente ou prospect, quando Jonas trouxer briefing de onboarding, ou para conferir se um cadastro está completo (status, fontes, dado pessoal). Inclui estrutura de BM, acessos sem credencial e restrições de compliance.
---

# Cadastro de cliente

## Antes de criar
1. Procurar se já existe: `memory/INDEX.md`, `knowledge/clients/`, `knowledge/archive/` (inclusive com outro nome ou grafia). Duplicado conhecido já aconteceu (9Eixos).
2. Definir o slug: minúsculas, hífen, sem acento (`alma-clinic`).
3. Verificar se é concorrente de cliente ativo (mesmo segmento e região). Se for, Jonas decide se entra no grupo de isolamento do `CLAUDE.md`.

## Criar
1. `py -3 scripts/bk.py cadastro-novo <slug> "<Nome>"`: cria `perfil.md` e `fontes.md` a partir do `_TEMPLATE`. Não sobrescreve.
2. Preencher `perfil.md` a partir do briefing (`templates/briefing.md` como roteiro de perguntas):
   - relacionamento (ativo/prospect), escopo, negócio, o que **não** faz, público, atendimento e funil, estrutura de contas;
   - BM: ativos no portfólio do **próprio cliente**, Beekeeper como parceira. Nunca ativos novos no BM da agência (limite atingido e risco financeiro);
   - acessos: só "quem concedeu e a quê". Nunca senha, token ou link com token.
3. Criar `marca.md`, `oferta.md`, `campanhas.md`, `kpis.md`, `decisoes.md` só se houver conteúdo real.
4. Cada fato: origem no cabeçalho, status padrão `a validar` (briefing) ou `histórico`; exceções no fato.
5. Registrar o briefing como fonte em `fontes.md`.
6. Restrições de compliance: escrever a **proposta** no resumo para o Jonas. A gravação em `knowledge/agency/compliance-matrix.md` exige aprovação (D-012).
7. Atualizar `memory/INDEX.md` (tabela de clientes ativos).

## Conferir
`py -3 scripts/bk.py cadastro-checar <slug>`: arquivos obrigatórios, cabeçalho de status, `confirmado` sem data, possível dado pessoal.

## Saída
Arquivos criados, lacunas (viram `memory/OPEN_QUESTIONS.md`), proposta de compliance e de grupo de isolamento para aprovação.

## Nunca
- Gravar nome, telefone ou CPF de lead/associado.
- Marcar `confirmado` sem validação do Jonas.
- Ler cadastro de outro cliente "para usar de modelo": o modelo é o `_TEMPLATE`.
