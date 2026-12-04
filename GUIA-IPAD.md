# Guia da Letícia: trabalhar pelo iPad

> Criado em 03/12/2026. Se algo aqui ficar diferente do que o app mostra, vale o app: avise o Jonas para corrigir o guia.

## O que você tem
Esta pasta é a base da Beekeeper: a ficha de cada cliente, o histórico das conversas do Jonas com cada um, os playbooks, as regras e os agentes (Chiara, Nami, Simba, Brad e os outros). Ela fica num repositório privado no GitHub, então o iPad acessa mesmo com o notebook do Jonas desligado.

Comece por:
1. `knowledge/agency/preferencias-jonas.md`: o que o Jonas aprova e reprova. Leia uma vez com calma.
2. `docs/prompts-por-cliente.md`: o prompt de abertura de cada cliente.
3. `knowledge/clients/<cliente>/historico-conversas.md`: tudo o que já foi feito com aquele cliente.

## Duas formas de trabalhar
| | Pela nuvem (GitHub) | Remote Control (notebook ligado) |
|---|---|---|
| Quando | sempre | só com o notebook do Jonas ligado e o app Claude aberto nele |
| O que aparece | conversas novas, com a base inteira | as conversas do Jonas, do jeito que estão na barra lateral dele |
| Pastas do Desktop (sites, vídeos, Remotion) | não | sim |
| Histórico completo das conversas | resumido nos `historico-conversas.md` | completo |

No dia a dia, use a nuvem: as suas conversas por cliente ficam guardadas na conta e não somem quando o notebook fecha.

Use o Remote Control só quando precisar de arquivo que só existe no notebook (vídeo, site, arte em Remotion). Ele desliga toda vez que o app do notebook fecha: peça ao Jonas para ligar o botão Remote Control só na conversa que você precisa.

## Primeira vez no iPad
1. Abra o app Claude, entre na conta e vá na aba **Code**.
2. Crie uma sessão nova e escolha o repositório **Beekeeper-AI**. Se ele não aparecer, o GitHub ainda não foi ligado à conta: peça ao Jonas.
3. Abra uma conversa para cada cliente com o prompt de `docs/prompts-por-cliente.md` e dê a ela o nome do cliente em maiúsculas.

## Regras que não mudam
- **Uma conversa por cliente.** Nunca peça dados de um cliente na conversa de outro. AGSMB, Maxcar, 9Eixos e Aprova Brasil são concorrentes: nada de um aparece no trabalho do outro.
- **Nada sai sem o Jonas aprovar:** publicar, agendar post, mexer em anúncio ou orçamento, mandar WhatsApp ou e-mail, responder avaliação. O Claude prepara, o Jonas aprova.
- **Sem preço da Beekeeper** em nada público.
- **Sem senha, token ou nome de lead** nos arquivos. Lead vira Lead-001, Lead-002.
- Financeiro e contratos da agência não ficam nesta base, de propósito.

## Como o seu trabalho volta para o Jonas
- No fim do dia, em cada conversa que mexeu em algo, cole o prompt "Fim do dia" de `docs/prompts-por-cliente.md`. O Claude atualiza o histórico do cliente e envia ao GitHub.
- O notebook do Jonas tem um mensageiro automático que roda a cada 2 horas, das 8h às 20h. Ele junta o que você enviou na base dele e manda para o GitHub o que mudou lá. Você não precisa fazer nada além do "Fim do dia".
- Se o notebook estiver desligado, as suas mudanças esperam no GitHub e entram quando ele ligar.
- Entregas (textos, roteiros, relatórios) ficam em `reports/<cliente>/`. As imagens dos relatórios ficam só no notebook.

## O que o iPad não faz
- Abrir os arquivos do Desktop do notebook: sites, vídeos em 4K, Remotion, Whisper. Para isso, use o Remote Control ou peça ao Jonas.
- Rodar as rotinas agendadas (bom-dia da gerente, registro da Creuza, envios do CRM). Elas rodam no notebook.
