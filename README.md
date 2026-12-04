# Beekeeper AI OS

Centro operacional de inteligência da Beekeeper Agência de Marketing, rodando no Claude Code. Conhecimento em Markdown, scripts em Python (biblioteca padrão), Git local.

## Fora do notebook (iPad, nuvem)
Veja `GUIA-IPAD.md` e os prompts de abertura por cliente em `docs/prompts-por-cliente.md`.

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

## Agentes (beta)
Peça pelo papel ou pelo nome; a sessão principal chama o agente certo. Todos em beta: testados só com dados sintéticos.

| Para | Agente | Exemplo de pedido |
|---|---|---|
| inbox, cadastro, fontes, isolamento | `gestor-conhecimento` | "Faz a triagem do inbox" |
| auditoria Meta/Google, rastreamento | `gestor-trafego` | "Audita o Meta da Altiv com o export do inbox" |
| relatório semanal/mensal, funil, leads | `analista` | "Relatório semanal da 9Eixos" |
| revisão antes de entregar | `revisor` | "Revisa esta legenda da Alma" |
| roteiro, carrossel, legenda, YouTube, pauta | `social-media` | "3 roteiros de vídeo para a Marrom" |
| arte estática, briefing criativo | `designer` | "Arte de feed e stories com este texto" |
| legenda SRT, formatos, plano de edição | `editor-video` | "Prepara a edição do vídeo do inbox" |
| SEO de site e blog | `seo-site` | "Audita a página de serviço da Faktor" |
| Google Perfil da Empresa | `gmn` | "8 posts de GMN do mês para o Center Pet" |

Ferramenta por trás: `py -3 scripts/bk.py -h` (comandos locais, sem rede).

## Roteiro mínimo de uso
1. **Abrir:** `cd C:\Users\Jonas\Documents\Beekeeper-AI` e `claude` (ou VS Code + terminal). Primeira mensagem: "Leia memory/STATE.md e me diga onde paramos."
2. **Jogar um arquivo no inbox:** salvar como `inbox/<slug>_<tipo>_<AAAA-MM-DD>.<ext>` (ex.: `inbox/altiv-capital_export-meta_2026-11-03.csv`) e pedir "faz a triagem do inbox". Sem cliente definido, a triagem só lê os nomes dos arquivos.
3. **Pedir uma auditoria:** "Audita o Meta da <cliente> com o export do inbox". Sai um rascunho em `reports/<slug>/`, com achados, ações e dados que faltam. O que mexe na conta vem como proposta para você aprovar.
4. **Cadastrar um cliente:** "Cadastra o cliente <nome>, segmento <x>" + o briefing. Ver também "Cadastrar cliente" abaixo.
5. **Antes de entregar:** "passa no revisor". Ação externa (publicar, subir, enviar) é sempre sua.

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
- Testes: `py -3 -m unittest discover -s tests` (164 em 30/10/2026).
- Antes de commit: `py -3 scripts/verificar_higiene.py` (UTF-8, sem BOM, sem segredos, CLAUDE.md < 200 linhas).
- Commit: `git add -A` e `git commit -m "..."`. Sem remoto e sem push.
- Fim de sessão: atualizar `memory/STATE.md` e `docs/CHANGELOG.md`.
- Repetir teste de bloqueio após atualização grande do Claude Code (método em `docs/INTEGRATIONS.md`).

## Documentação
`docs/ENVIRONMENT.md` · `docs/ARCHITECTURE.md` · `docs/SECURITY.md` · `docs/INTEGRATIONS.md` · `docs/ROADMAP.md` · `docs/CHANGELOG.md` · `docs/briefing/`
