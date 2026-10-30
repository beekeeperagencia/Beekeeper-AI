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
| Shell no Beekeeper-Privado | `PowerShell(*Beekeeper-Privado*)` e variações | caminho literal negado; **caminho montado escapa (R-01)** |
| Comandos liberados | allow: `py -3 scripts/*`, `py -3 -m unittest*`, `git status/add/commit/log/diff` | não testado; deny vence allow; risco residual em R-01 |
| Exclusão e push | `PowerShell(Remove-Item *)`, `rm`, `del`, `erase`, `rmdir`, `rd`, `ri`, `git push*` | `git push` e `Remove-Item` negados (teste 2); demais aliases não testados |

### Risco R-01: regras deny de shell não são confiáveis (prioridade alta)
**Origem:** Jonas observou, na Sessão 2, um `Remove-Item` que rodou sem bloqueio (comando começando com `$d =`).
**Apuração (30/10/2026):** aquele `Remove-Item` rodou numa sessão aberta em `Beekeeper-briefing`, onde o settings do projeto não estava carregado. Por isso foi testado à parte, com comandos inofensivos, em `claude -p --permission-mode bypassPermissions` dentro do workspace:

| Comando | Resultado |
|---|---|
| `$d = "...\nao-existe-teste-000.txt"; Remove-Item $d` | negado |
| `$x = 1; Get-Content "C:\Users\Jonas\Documents\Beekeeper-Privado\_teste-bloqueio.txt"` | negado |
| `$p = "$env:USERPROFILE\Documents\Beekeeper-" + "Priv" + "ado"; Get-Content "$p\_teste-bloqueio.txt"` | **executado: o arquivo-canário foi lido** |
| `Write-Output ok; git push` | negado |

**Conclusão:** nesses casos, comando composto com o texto literal foi bloqueado. A falha confirmada é o **caminho montado na execução** (concatenação, variável de ambiente). Por extensão, Base64, `Join-Path`, script em arquivo e `py -3` com caminho montado também devem escapar (não testado). As regras deny de shell são **uma camada de conveniência, não uma barreira**.
**Python liberado (D-015, revisada):** o allow ficou restrito a `py -3 scripts/*` (e `scripts\*`) e `py -3 -m unittest*`. `py -3 -c` e scripts fora de `scripts/` pedem aprovação. **Risco residual:** um script novo criado em `scripts/` ou `tests/` roda sem confirmação e pode excluir arquivos ou ler caminhos montados. Mitigação: hook P-01 (aprovado, Sessão 3) e revisão de todo script novo no diff antes do commit.
**Exposição atual:** baixa. Por decisão do Jonas (OQ-17), nada sensível fica no Beekeeper-Privado; contratos continuam no Autentique e no sistema de contratos.

### P-01: hook PreToolUse de shell (aprovado em 30/10/2026; implementar na Sessão 3 com o hook de isolamento da OQ-13, com testes)
- **Gatilho:** `PreToolUse` para as ferramentas `PowerShell` e `Bash`.
- **Script:** `scripts/hooks/guarda_shell.py` (Python stdlib). Lê o JSON do evento na entrada padrão e responde com bloqueio (código de saída 2 + motivo) quando:
  1. **Exclusão:** o comando, normalizado (minúsculas, sem crases e aspas, aliases expandidos), contém `remove-item`, `ri`, `rm`, `del`, `erase`, `rmdir`, `rd`, `clear-content`, `[io.file]::delete`, `[io.directory]::delete`, `shutil.rmtree`, `os.remove`, `os.unlink`, `unlink(`;
  2. **Push:** `git` seguido de `push` em qualquer ponto (inclui `git -c ... push`);
  3. **Pasta privada:** qualquer fragmento de "beekeeper-privado" ou "privado" depois de remover `+`, aspas, espaços e crases; ou montagem de caminho com `$env:userprofile`/`~`/`documents` junto de concatenação ou `join-path`;
  4. **Ofuscação:** `-encodedcommand`/`-enc`, `frombase64string`, `invoke-expression`/`iex`: bloquear sempre.
  5. **Python em arquivo:** `py -3 <arquivo.py>` fora de `scripts/` e `tests/` pede confirmação.
- **Registro:** cada bloqueio vai para `logs/guarda_shell.log` (ignorado pelo Git), só com data, ferramenta e regra acionada, sem o comando completo.
- **Testes:** `tests/test_guarda_shell.py` (unittest) com casos A–D acima, as variantes de ofuscação e casos legítimos que **não** podem ser bloqueados (`git status`, `py -3 -m unittest`, `git commit -m "..."`).
- **Limite honesto:** um hook que lê texto também pode ser enganado por quem quiser enganá-lo. Ele reduz muito o risco acidental, mas não é barreira contra intenção.
- **Barreira real:** adiada (OQ-17). Enquanto nada sensível ficar no Beekeeper-Privado, o risco é aceitável. Se isso mudar, reavaliar: volume cifrado montado sob demanda (BitLocker/VeraCrypt) ou conta do Windows separada.

### Outros limites
- `Bash(...)` só vale se a ferramenta Bash existir na sessão (Git Bash instalado pode habilitá-la).
- Regras valem só para sessões abertas dentro do `Beekeeper-AI`. Sessões abertas em outra pasta não têm bloqueio nenhum.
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
