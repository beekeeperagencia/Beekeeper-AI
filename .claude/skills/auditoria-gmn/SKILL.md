---
name: auditoria-gmn
description: Auditoria de Google Perfil da Empresa (GMN) de cliente da Beekeeper - categorias, NAP x site x cadastro, horário, fotos, produtos, posts recentes, avaliações (média, pendentes, temas negativos, respostas) e métricas/posição no mapa via Abency em leitura. Use para diagnóstico de SEO local, perfil novo, queda de ligações/rotas ou rotina mensal de avaliações.
---

# Auditoria de GMN

## Entradas
- Cliente (slug). Abency: `gbp_overview` (métricas e palavras-chave), `gbp_reviews` (avaliações), `gbp_geogrid` (posição no mapa, consome cota: pedir confirmação).
- Cadastro: nome, endereço, telefone/WhatsApp, site, categorias definidas, horário.

## Procedimento
1. **Dados do perfil (gbp_overview):** registrar período e data da consulta. Métricas (buscas, visualizações, ligações, rotas, cliques no site) com período comparável.
2. **NAP:** comparar nome, endereço e telefone do perfil com o cadastro e com o site (`bk.py seo-pagina --nap`). Divergência é o primeiro item do plano.
3. **Categorias:** principal coerente com o serviço que mais vende; secundárias sem exagero. Registrar a decisão do Jonas no cadastro.
4. **Avaliações (gbp_reviews):** montar JSON **sem nome do autor** (`nota`, `data`, `respondida`, `texto`) e rodar `py -3 scripts/bk.py gmn-avaliacoes <arquivo.json>`. Pendentes com mais de 7 dias viram lista de respostas sugeridas (validar com `bk.py revisar --tipo gmn`; em saúde, nunca confirmar que a pessoa é paciente).
5. **Posts e produtos:** frequência no mês x escopo do Kanban; produtos com título até 58 caracteres.
6. **Geogrid** (só com confirmação): posição por ponto do mapa para 1 a 3 termos. Amostra de um dia é foto, não tendência.
7. Plano em ordem: NAP e categoria → avaliações pendentes → posts/produtos → fotos → acompanhamento.

## Saída
`reports/<slug>/AAAA-MM-DD_auditoria-gmn.md` com fonte e data de cada número, plano e respostas sugeridas. Revisão pelo `revisor`. Publicar resposta ou editar perfil é ação do Jonas.

## Limites honestos
- Posição no mapa depende de distância, relevância e proeminência; nenhuma ação garante ranking.
- O formato exato que o Abency devolve não foi testado nesta sessão: conferir campos na primeira execução real.
