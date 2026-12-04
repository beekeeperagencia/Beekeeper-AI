# Beekeeper: ferramentas e sistemas

> Origem: SEED (29/10/2026) e diagnóstico da Sessão 1 · Status padrão: histórico · Última revisão: 29/10/2026
> "Existe no ecossistema" não significa "disponível para o Claude Code". Disponibilidade real: `docs/INTEGRATIONS.md`.

## Conectores e SaaS
| Ferramenta | Uso | Disponível no Claude Code? |
|---|---|---|
| MCP Abency | Meta Ads, Google Ads, GA4, GSC, GBP, GTM, WordPress, Brevo, Canva, posts sociais, keywords | Sim, conector Claude.ai. Leitura liberada, escrita bloqueada [confirmado por teste 29/10/2026] |
| MCP CarrosseiA (pago) | Carrosséis | Sim, conector Claude.ai. `criar_carrossel` bloqueado |
| Canva (conector oficial) | Buscar, ler, criar, preencher, redimensionar e exportar designs | Sim, conectado em 12/11/2026. Leitura liberada; criar, editar, exportar e comentar pedem confirmação (`docs/INTEGRATIONS.md`) |
| ElevenLabs (conector) | Imagem, vídeo, voz, transcrição e agentes de voz/WhatsApp | Sim, conector Claude.ai [regras de permissão ainda não definidas] |
| Meta Ads (conector oficial) | Leitura e gestão de campanhas, insights, Biblioteca de Anúncios | Sim, usado nos relatórios diários de nov/2026 [regras de permissão ainda não definidas] |
| Kommo CRM | Alma Clinic, Altiv Capital | Não |
| WhatsApp Business | Atendimento dos clientes | Não |
| ExeChat | AGSMB | Não |
| Autentique | Contratos (Letícia) | Não |

## Infra própria
- GitHub (organização beekeeperagencia, GitHub Pages), Netlify, Supabase, Railway.
- Sites WordPress (Elementor + Yoast ou Rank Math).

## Sistemas internos (HTML)
- Dashboards em GitHub Pages: Finanças Pessoais, Kanban, Fluxo de Caixa, CRM de Prospecção, Relatório de Performance, Onboarding, calendário de conteúdo. Tema grafite escuro, persistência local.
- **Kanban interno:** fonte de verdade para clientes ativos. Snapshot de 29/10/2026 refletido nos cadastros.
- **Sistema multi-cliente de performance:** seletor de cliente, import de CSV do Meta Ads com detecção de duplicata, import de orçamentos por planilha colada e por PDF, pipeline com status, filtro por período com sobreposição, exportação em PDF. Lógica reaproveitável no parser da Fase 2 se Jonas fornecer o arquivo.
- **Beekeeper Rank Pro** (réplica de georanking) e **Dashboard de GMN** (pendente de cota da API Google).
- **Sistema de Contratos + Fluxo de Caixa** (HTML + Supabase, Netlify): vencimentos, renovações, reajustes; usado por Jonas e Letícia. Dívidas de segurança em `docs/SECURITY.md`.
- Scraper de Google Maps (Playwright/Python) para oficinas, base da ideia de prospecção automatizada.

## Notas técnicas
- Imagens geradas com Python/Pillow: símbolos Unicode viram quadrados vazios; usar formas desenhadas.

## Colmeia (sistema próprio, 16/11/2026)
- Rastreio de leads do WhatsApp por anúncio e envio das etapas à Meta (API de Conversões para mensagens), no estilo do Tintim, sem mensalidade por cliente. Login e layout da Beekeeper; um espaço por cliente com login da equipe dele.
- Código em `Desktop/beekeeper-colmeia` (Cloudflare Worker + D1). Guia de conexão por cliente: `docs/conectar-cliente.md`.
- Situação em 16/11: pronto e testado localmente (simulação completa); falta publicar na Cloudflare e conectar o piloto (Altiv). Requisito do cliente: WhatsApp na API oficial (coexistência).
