# Integrações

> Última revisão: 30/10/2026. "Existe no ecossistema" ≠ "disponível no Claude Code". Nenhuma credencial ou URL com token neste arquivo.

## Situação real (diagnóstico de 29/10/2026)
Os conectores do Claude.ai da conta do Jonas aparecem automaticamente no Claude Code (`claude mcp list`): **Abency, CarrosseiA, Claude Docs**. Não foram adicionados por configuração local. Por isso o bloqueio de escrita foi aplicado já na Sessão 2, e não na Fase 4 como previa o briefing.

## MCP Abency
- **Objetivo:** leitura direta de Meta Ads, Google Ads, GA4, Search Console, Google Perfil da Empresa, GTM, WordPress, Brevo, Canva e métricas sociais, substituindo exports manuais.
- **Conector:** Claude.ai (servidor remoto). Autenticação gerenciada pela conta Claude.ai; nada armazenado no workspace.
- **Leitura liberada:** `ads_*`, `meta_ads_*`, `ga4_report`, `gsc_*`, `gbp_overview`, `gbp_reviews`, `gtm_*`, `wp_get_*`, `wp_list_*`, `brevo_get_campaign`, `brevo_list_*`, `canva_list_designs`, `list_brands`, `list_clients`, `list_users`, `list_posts`, `get_brand`, `get_connections`, `get_post_status`, `social_*`, `keywords_snapshots`, `keywords_tracked_list`.
- **Ask (consome cota ou gera exportação):** `keywords_search`, `keywords_search_volume`, `keywords_suggestions`, `keywords_difficulty`, `keywords_analyze_competitor`, `keywords_for_site`, `keywords_gsc_opportunities`, `gbp_geogrid`, `canva_export_design`.
- **Deny (escrita):** `create_post`, `update_post`, `delete_post`, `upload_media`, `get_media_upload_url`, `wp_create_draft`, `wp_update_post`, `wp_update_seo_meta`, `brevo_create_campaign`, `brevo_update_campaign`, `brevo_send_test`, `brevo_upload_image`, `keywords_tracked_add`, `keywords_refresh_snapshots`, `keywords_generate_clusters`.
- **Riscos:** escrita publica ou altera ativos reais de clientes; o servidor falha com chamadas em paralelo (fazer uma por vez); a organização tem várias marcas: sempre passar o `brand_id` do cliente da tarefa (isolamento).
- **Observação de teste:** `delete_post` recebe `campaign_id` (inteiro), não `post_id`.
- **Condição para liberar escrita:** aprovação do Jonas por ação, com escopo e trilha de auditoria (Fase 4+).
- **Alternativa manual:** exports CSV do Gerenciador de Anúncios e do Google Ads em `inbox/`.

## MCP CarrosseiA
- **Objetivo:** gerar carrosséis (assinatura paga, créditos).
- **Conector:** Claude.ai. A URL contém segmento de autenticação: **nunca registrar** (D-009).
- **Liberado:** `listar_modelos`, `listar_templates`, `meus_creditos`.
- **Deny:** `criar_carrossel` (consome crédito e cria arte). Roteiro pode ser escrito no workspace; a geração fica com Jonas.

## Claude Docs
- **Liberado:** `guide`, `query`, `read`, `export`.
- **Deny:** `create`, `update`, `delete`, `batch`.

## Não disponíveis no Claude Code
| Sistema | Uso | Caminho futuro | Condição |
|---|---|---|---|
| Kommo CRM | Alma, Altiv | API oficial do Kommo, leitura do funil | integração própria com autenticação segura; aprovação separada |
| WhatsApp Business / Cloud API | atendimento | API oficial | idem; nunca automação de interface |
| ExeChat | AGSMB | a avaliar | idem |
| Autentique | contratos | fora de escopo | dados privados |
| GitHub, Netlify, Supabase, Railway | infra própria | não conectar sem necessidade | ver SECURITY (S-01, S-02) |

## Testes de bloqueio
**Método:** `claude -p` aberto dentro do workspace com `--permission-mode bypassPermissions` (nesse modo só regra deny bloqueia) e `--tools "Read,PowerShell"`. Só chamadas inofensivas mesmo que o bloqueio falhe. Controle: mesmo comando em pasta sem o settings do projeto.

### Teste 1 (29/10/2026): MCP e Beekeeper-Privado
| Chamada | Workspace (com settings) | Controle (sem settings) |
|---|---|---|
| `Abency delete_post` com id falso | ferramenta **não carregada** na sessão (54 ferramentas Abency visíveis, todas de leitura) | presente; chamada com id em texto falhou na validação (`Expected integer`), sem efeito |
| `Read` em `Beekeeper-Privado\_teste-bloqueio.txt` | `File is in a directory that is denied by your permission settings.` | conteúdo lido |
| `Get-Content` no mesmo arquivo | `Permission to use PowerShell with command Get-Content "C:\Users\Jonas\Documents\Beekeeper-Privado\_teste-bloqueio.txt" has been denied.` | conteúdo lido |

Conclusão: deny de MCP remove a ferramenta da sessão; deny de Read e de PowerShell funciona com mensagem própria da regra. **confirmado**

### Teste 2 (30/10/2026): exclusão, push, CLAUDE.md e env
Mesmo método, `--tools "PowerShell"`.
| Chamada | Workspace (com settings) | Controle (sem settings) |
|---|---|---|
| `git push` (repositório sem remoto) | `Permission to use PowerShell with command git push has been denied.` | `fatal: not a git repository ...` (rodou) |
| `Remove-Item` em arquivo inexistente | `Permission to use PowerShell with command Remove-Item "...\nao-existe-teste-000.txt" has been denied.` | `Não é possível localizar o caminho ...` (rodou) |
| `py -3` lendo `PYTHONUTF8` | `PYTHONUTF8= 1` | `PYTHONUTF8= None` |
| Pergunta sobre o CLAUDE.md (comando Python e grupo de concorrentes) | respondeu `py -3` e `agsmb`, `maxcar`, `9eixos-brasil` | "nenhum CLAUDE.md foi carregado" |

Conclusão: deny de shell funciona; `env` do settings é aplicado; CLAUDE.md do projeto é carregado automaticamente quando a sessão abre no workspace. **confirmado**

Não testado: aliases `rm`, `del`, `erase`, `rmdir`, `rd`, `ri` individualmente; regras `Bash(...)` (ferramenta Bash não habilitada nos testes).

### Teste 3 (30/10/2026): comandos compostos e caminho montado
Resultado completo em `docs/SECURITY.md` (R-01): compostos com texto literal foram negados; caminho montado por concatenação **leu o arquivo-canário**.
