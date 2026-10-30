# Beekeeper AI OS

Centro operacional de inteligência da Beekeeper Agência de Marketing, rodando no Claude Code. Conhecimento em Markdown, scripts em Python (biblioteca padrão), Git local.

## Iniciar
```powershell
cd C:\Users\Jonas\Documents\Beekeeper-AI
claude
```
Ou abra a pasta no VS Code (`code .`) e rode `claude` no terminal integrado.
As regras do projeto (`CLAUDE.md` e `.claude/settings.json`) só valem quando o Claude Code é aberto **dentro desta pasta**.

Primeira mensagem sugerida numa sessão nova: "Leia memory/STATE.md e me diga onde paramos."

## Operar
- **Trabalhar para um cliente:** cite o cliente pelo nome ou slug. O Claude lê só a pasta dele, os playbooks e a compliance-matrix.
- **Arquivo novo de cliente (export, briefing, print):** coloque em `inbox/` com o nome `<slug>_<tipo>_<AAAA-MM-DD>.<ext>` e peça a triagem.
- **Relatório:** sai em `reports/<slug>/AAAA-MM-DD_<tipo>.md` no formato de `templates/relatorio.md`.
- **Ações externas** (anúncios, posts, CRM, WhatsApp, e-mail, WordPress): o Claude propõe; você executa ou aprova uma a uma. Escrita via MCP está bloqueada.

## Cadastrar cliente
1. Confirme que não existe (`memory/INDEX.md`, `knowledge/archive/`), inclusive com outro nome.
2. Copie `knowledge/clients/_TEMPLATE/` para `knowledge/clients/<slug>/` (minúsculas, hífen, sem acento).
3. Preencha `perfil.md` e `fontes.md`; crie os demais arquivos só com conteúdo real.
4. Regras de compliance vão para a seção do cliente em `knowledge/agency/compliance-matrix.md`.
5. Atualize `memory/INDEX.md`. Se for concorrente de outro cliente, atualize o grupo de isolamento no `CLAUDE.md`.
6. Ex-cliente: mover o conteúdo para `knowledge/archive/` e tirar do INDEX de ativos.

## Atualizar conhecimento sem duplicar
- Procure antes de escrever: o fato já existe? Atualize no lugar, com data e origem.
- Cada fato tem status: `confirmado`, `histórico`, `a validar`, `não disponível`. Só você confirma.
- Dado novo que contradiz o registrado: não sobrescreva; registre em `memory/OPEN_QUESTIONS.md` até decidir.
- Decisão vira entrada em `memory/DECISIONS.md`; aprendizado vira linha em `memory/LESSONS.md`.
- Toda evidência nova ganha linha em `fontes.md` do cliente.

## Manter
- Antes de commit: `py -3 scripts/verificar_higiene.py` (UTF-8, sem BOM, sem segredos, CLAUDE.md < 200 linhas).
- Commit: `git add -A` e `git commit -m "..."`. Sem remoto e sem push.
- Fim de sessão: atualizar `memory/STATE.md` e `docs/CHANGELOG.md`.
- Repetir teste de bloqueio após atualização grande do Claude Code (método em `docs/INTEGRATIONS.md`).

## Documentação
`docs/ENVIRONMENT.md` · `docs/ARCHITECTURE.md` · `docs/SECURITY.md` · `docs/INTEGRATIONS.md` · `docs/ROADMAP.md` · `docs/CHANGELOG.md` · `docs/briefing/`
