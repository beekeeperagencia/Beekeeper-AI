# inbox

Entrada de arquivos brutos para triagem: exports CSV, prints, briefings, PDFs.

- Tudo aqui é ignorado pelo Git (exceto este README).
- Nomeie com o cliente na frente: `<slug>_<tipo>_<AAAA-MM-DD>.<ext>` (ex.: `agsmb_meta-export_2026-10-31.csv`).
- Um cliente por arquivo. Nunca misture dados de clientes diferentes.
- A triagem registra a evidência em `knowledge/clients/<slug>/fontes.md`, extrai só o que é anonimizado e relevante e marca o status de cada fato.
- Dados pessoais (nomes de leads, telefones) não saem daqui.
