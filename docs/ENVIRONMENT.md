# Ambiente

> Diagnóstico da Sessão 1 (29/10/2026), aprovado por Jonas, com as instalações da Sessão 2. Revalidar a cada atualização relevante do Claude Code.

## Sistema
| Item | Valor | Status |
|---|---|---|
| Windows | 11 Pro 10.0.26200, cultura pt-BR, ACP 1252 / OEM 850 | confirmado |
| PowerShell | 7.6.9 (Core) em uso; 5.1 presente | confirmado |
| Claude Code | 2.1.312, nativo, `C:\Users\Jonas\.local\bin\claude.exe` | confirmado |
| PATH do Claude | `.local\bin` no PATH de usuário (persistente) | confirmado |
| Canal de atualização | `latest` no diagnóstico; Jonas decidiu `stable` (D-007), aplicação por ele | a validar |
| Documentos | `C:\Users\Jonas\Documents`, local, sem redirecionamento ao OneDrive | confirmado |
| LongPathsEnabled | 0 (limite de 260 caracteres): manter caminhos curtos | confirmado |
| Defender Controlled Folder Access | desligado | confirmado |

## Ferramentas
| Ferramenta | Versão / estado | Observação |
|---|---|---|
| Python | 3.14.7 via `py -3` | `python` e `python3` são atalhos quebrados da Microsoft Store |
| Git | 2.56.0.windows.3 | instalado na Sessão 2 (winget); `core.autocrlf=true` no sistema, neutralizado por `.gitattributes` |
| VS Code | 1.143.1, `code` no PATH | instalado na Sessão 2 (winget) |
| Node, npm | Node 26.13.0 (conferido em 12/11/2026) | usado pelos projetos de LP fora do workspace |
| gh | não instalado | desnecessário até agora |
| ffmpeg / ffprobe | 9.0.2 full build (Gyan), instalado em 12/11/2026 via winget com aprovação do Jonas | no PATH do usuário (`%LOCALAPPDATA%\Microsoft\WinGet\Packages\Gyan.FFmpeg_...\bin`); sessões abertas antes precisam do caminho completo. Teste: 9:16 e 4:5 com legenda e loudnorm OK. Fontes do usuário (ex.: Montserrat) só com `fontsdir` |
| Transcrição local (Whisper) | não instalada | OQ-20 |
| Microsoft Edge | `C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe` | usado em modo headless pelo designer para HTML → PNG; tamanho exato confirmado nos 3 formatos Meta (30/10/2026) |
| Pillow | não instalado | desnecessário: arte é renderizada pelo Edge |
| winget | disponível | |

## Codificação
- Console em UTF-8 (entrada e saída); PowerShell 7 grava UTF-8 sem BOM por padrão.
- Teste (29/10/2026): arquivo com "ção, ê, ã" gravado por `Set-Content -Encoding utf8NoBOM`, primeiros bytes `C3 A7 C3` (sem BOM), relido corretamente pelo PowerShell e por `py -3`. **confirmado**
- Saída de executáveis nativos pode vir em cp850 (acentos corrompidos). Mitigação: `PYTHONUTF8=1` na chave `env` do `.claude/settings.json` e `encoding="utf-8"` explícito no Python.

## Claude Code: onde ficam as coisas
| Recurso | Local | Status |
|---|---|---|
| CLAUDE.md de projeto | `Beekeeper-AI/CLAUDE.md` | carregado automaticamente: confirmado (teste 2, INTEGRATIONS) |
| CLAUDE.md de usuário | `~/.claude/CLAUDE.md` | não existe; não criar |
| Settings de projeto | `.claude/settings.json` (versionado) | confirmado por teste de deny |
| Settings local | `.claude/settings.local.json` (ignorado pelo Git) | não usado |
| Settings de usuário | `~/.claude/settings.json` (`theme`, `autoUpdatesChannel`) | confirmado |
| Agents de projeto | `.claude/agents/<nome>.md` (frontmatter `name`, `description`, `tools`) | confirmado na 2.1.308 (teste 6, INTEGRATIONS): 9 agentes reconhecidos |
| Skills de projeto | `.claude/skills/<nome>/SKILL.md` (frontmatter `name`, `description`) | confirmado (teste 6): 19 Skills listadas e invocáveis por `/nome` |
| Hooks | chave `hooks` no settings: `guarda_shell.py` e `registro_isolamento.py` | em uso desde a Sessão 3; confirmado (testes 5 e 6) |
| Memória automática | `~/.claude/projects/<caminho>/memory/`, índice `MEMORY.md`, por caminho de projeto, fora do repositório | confirmado (pasta existe) |
| MCPs | conectores Claude.ai herdados da conta: Abency, CarrosseiA, Claude Docs; nenhum em `~/.claude.json` | confirmado (`claude mcp list`) |
| Plugins | só marketplace oficial | confirmado |

## Comandos úteis
- Versão: `claude --version` · Saúde: `claude doctor` · MCPs: `claude mcp list`.
- Testes Python: `py -3 -m unittest discover -s tests` (164 testes em 30/10/2026).
- Ferramenta do projeto: `py -3 scripts/bk.py -h`.
- Python sempre a partir de arquivo em `scripts/`; nunca `py -3 -c` (pedido do Jonas, 30/10/2026).
- Higiene antes de commit: `py -3 scripts/verificar_higiene.py`.
