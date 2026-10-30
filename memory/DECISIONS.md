# Decisões

> Log cronológico. Mais recente no topo. Formato: `templates/decisao.md`. Alterar entradas existentes exige aprovação do Jonas.

### D-016 · 30/10/2026 · Regras deny de shell rebaixadas a camada de conveniência
- **Contexto:** teste com comando composto mostrou que caminho montado na execução escapa do deny de shell (`docs/SECURITY.md`, R-01).
- **Decisão:** registrar o risco; propor hook PreToolUse (P-01) sem implementar agora. A proteção do Beekeeper-Privado não é considerada garantida.
- **Quem decidiu:** Jonas (registro e proposta); implementação pendente (OQ-16).

### D-015 · 30/10/2026 · Lista allow de comandos
- **Decisão:** allow sem confirmação para `py -3 *`, `git status`, `git add`, `git commit`, `git log`, `git diff`. O deny continua prevalecendo sobre o allow.
- **Risco aceito:** `py -3 *` executa Python arbitrário sem confirmação (SECURITY R-01, agravante).
- **Quem decidiu:** Jonas.

### D-014 · 30/10/2026 · Aprova Brasil sem cadastro
- **Decisão:** a prospect Aprova Brasil não ganha cadastro em `knowledge/`. Slug retirado do CLAUDE.md e da compliance-matrix.
- **Quem decidiu:** Jonas.

### D-013 · 30/10/2026 · Template de cliente completo
- **Decisão:** `_TEMPLATE/` tem README, perfil, marca, oferta, campanhas, kpis, decisoes e fontes. No cadastro real, cria-se só o que tiver conteúdo (perfil e fontes obrigatórios).
- **Histórico:** os 6 arquivos foram recusados por engano e recriados no mesmo dia.
- **Quem decidiu:** Jonas.

### D-012 · 30/10/2026 · Compliance em fonte única
- **Decisão:** regras de compliance ficam só em `knowledge/agency/compliance-matrix.md`. Cadastros apontam para a seção do cliente; não há `compliance.md` por cliente.
- **Motivo:** evitar duas versões divergentes da mesma regra.
- **Quem decidiu:** proposta do Claude na Sessão 2 [a validar por Jonas].

### D-011 · 30/10/2026 · LESSONS fora das tarefas de cliente
- **Decisão:** `memory/LESSONS.md` cita clientes e números e não é lido em tarefa de cliente. Heurísticas genéricas (do briefing) ficam em `knowledge/playbooks/heuristicas-auditoria.md`.
- **Motivo:** isolamento entre concorrentes.
- **Quem decidiu:** proposta do Claude na Sessão 2 [a validar por Jonas].

### D-010 · 30/10/2026 · Convenção de status por cabeçalho
- **Decisão:** cada arquivo de cadastro declara origem e status padrão no cabeçalho; exceções marcadas no fato (`[confirmado ...]`, `[a validar]`, `não disponível`).
- **Quem decidiu:** proposta do Claude na Sessão 2.

### D-009 · 29/10/2026 · URL do CarrosseiA é segredo
- **Decisão:** a URL do conector CarrosseiA nunca aparece em docs, logs ou commits. `scripts/verificar_higiene.py` procura o padrão antes de cada commit.
- **Quem decidiu:** Jonas.

### D-008 · 29/10/2026 · Piloto da Fase 3 condicionado
- **Decisão:** piloto com AGSMB se Jonas entregar os exports de set/out até 15/11/2026; senão, Altiv Capital.
- **Motivo:** contrato da AGSMB termina em 31/12/2026; sem dados de set/out o piloto não cabe no prazo.
- **Critério de revisão:** 15/11/2026.
- **Quem decidiu:** Jonas, a partir de proposta do Claude.

### D-007 · 29/10/2026 · Canal de atualização stable
- **Decisão:** Claude Code no canal `stable`. Jonas aplica o comando (não alterado pelo Claude).

### D-006 · 29/10/2026 · Dados privados fora do workspace
- **Decisão:** contratos e financeiro em `C:\Users\Jonas\Documents\Beekeeper-Privado`, com deny de Read/Edit e de comandos de shell que citem a pasta.
- **Alternativa descartada:** `private/` dentro do workspace (continuaria legível pelo Claude).
- **Quem decidiu:** Jonas.

### D-005 · 29/10/2026 · Skills da Fase 2
- **Decisão:** `auditoria-meta-ads`, `relatorio-performance` e `triagem-inbox` (no lugar de `onboarding-cliente`).
- **Motivo:** o Gestor de Conhecimento precisa de procedimento de uso semanal; onboarding é raro e já está coberto por `_TEMPLATE/` e `templates/briefing.md`.
- **Quem decidiu:** Jonas, a partir de proposta do Claude.

### D-004 · 29/10/2026 · MCPs com escrita bloqueada
- **Contexto:** os conectores do Claude.ai (Abency, CarrosseiA, Claude Docs) já estavam ativos no Claude Code, com escrita disponível.
- **Decisão:** deny para toda ferramenta de escrita (Abency, `criar_carrossel`, escrita do Claude Docs); leitura liberada; pesquisa de keywords, geogrid e `canva_export_design` em `ask` (consomem cota ou geram exportação).
- **Evidência:** teste de bloqueio em `docs/INTEGRATIONS.md`.
- **Quem decidiu:** Jonas.

### D-003 · 29/10/2026 · Shell destrutivo bloqueado
- **Decisão:** deny para `git push`, `Remove-Item`, `rm`, `del`, `erase`, `rmdir`, `rd`, `ri`. Exclusões passam por Jonas.
- **Quem decidiu:** Jonas.

### D-002 · 29/10/2026 · Git e VS Code instalados
- **Decisão:** Git 2.56.0 e VS Code 1.143.1 via winget. Git só local, sem remoto.
- **Quem decidiu:** Jonas.

### D-001 · 29/10/2026 · Local do workspace e arquitetura
- **Decisão:** `C:\Users\Jonas\Documents\Beekeeper-AI` (local, sem OneDrive, sem acento). Arquitetura de `docs/ARCHITECTURE.md`. Orquestrador dispensado: a sessão principal faz esse papel.
- **Quem decidiu:** Jonas aprovou a proposta da Sessão 1.
