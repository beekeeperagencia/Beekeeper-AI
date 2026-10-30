# Segurança

> Última revisão: 30/10/2026. Nunca copiar chave, token, senha ou URL de conector com token para este arquivo.

## Regras do workspace
- Sem segredos em Markdown, logs, scripts ou commits. `.gitignore` cobre `.env*`, chaves, `credentials*.json`, `token*.json`, `client_secret*.json`.
- A URL do conector CarrosseiA contém segmento de autenticação: nunca registrar (D-009). Verificação automática em `scripts/verificar_higiene.py`.
- LGPD: nomes de leads e associados nunca entram na base; relatórios usam Lead-001. Arquivos brutos ficam em `inbox/` (não versionado).
- Contratos e financeiro: `C:\Users\Jonas\Documents\Beekeeper-Privado`, fora do workspace.
- Git só local. Sem remoto, sem push (deny no settings).

## Controles técnicos (`.claude/settings.json`)
| Controle | Regra | Teste |
|---|---|---|
| Escrita de MCP | deny por nome de ferramenta | ferramenta some da sessão (ver INTEGRATIONS) |
| Leitura do Beekeeper-Privado | `Read(~/Documents/Beekeeper-Privado/**)`, `Edit(...)` | negado: `File is in a directory that is denied by your permission settings.` |
| Shell no Beekeeper-Privado | `PowerShell(*Beekeeper-Privado*)` e variações | negado: `Permission to use PowerShell with command Get-Content "...\_teste-bloqueio.txt" has been denied.` |
| Exclusão e push | `PowerShell(Remove-Item *)`, `rm`, `del`, `erase`, `rmdir`, `rd`, `ri`, `git push*` | `git push` e `Remove-Item` negados (teste 2); demais aliases não testados |

### Limites conhecidos (não confiar só nas regras)
- Regras de shell casam por texto do comando. Caminho montado por variável (`$env:USERPROFILE\Documents\Beekeeper-Privado`) ou alias não listado pode escapar. A defesa principal continua sendo a instrução no CLAUDE.md e a pasta ficar fora do workspace.
- `Bash(...)` só vale se a ferramenta Bash existir na sessão (Git Bash instalado pode habilitá-la).
- Regras valem só para sessões abertas dentro do `Beekeeper-AI`.
- Arquivo-canário: `Beekeeper-Privado\_teste-bloqueio.txt`, usado para repetir o teste.

## Dívidas de segurança conhecidas (fora do escopo de execução sem autorização)
| # | Sistema | Problema | Risco | Prioridade |
|---|---|---|---|---|
| S-01 | Sistema de Contratos + Fluxo de Caixa (Supabase) | políticas RLS "Allow all" e chave pública embutida no HTML | quem tiver a chave lê e altera contratos e pagamentos | **alta** |
| S-02 | Beekeeper Rank Pro | chama a API da Anthropic direto do navegador com header de acesso direto | chave exposta a quem abre a página | alta |
| S-03 | Dashboard de GMN (Google Cloud OAuth) | credenciais OAuth | nunca podem entrar em repositório | média |
| S-04 | Sistema de contratos | senhas de login possivelmente em código | verificar se existem em código ou Markdown | média |

Correção sugerida (sem execução): S-01 políticas RLS por usuário autenticado e revisão das chaves; S-02 proxy/backend que guarde a chave; S-03/S-04 varredura dos repositórios da organização por segredos.
