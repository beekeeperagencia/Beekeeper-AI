---
name: auditoria-rastreamento
description: Auditoria de rastreamento de um cliente da Beekeeper em modo leitura: Meta Pixel e API de Conversões, GA4, Google Tag Manager, conversões do Google Ads e cliques/conversas de WhatsApp. Use quando faltarem conversões, números não baterem entre plataformas, antes de otimizar campanha por conversão ou ao assumir conta nova.
---

# Auditoria de rastreamento (somente leitura)

## Entradas
- Cliente (slug) e URL das páginas que recebem tráfego (site, LP).
- HTML salvo da página (Jonas salva com Ctrl+S em `inbox/<slug>_print_<data>.html`, ou o agente lê com ferramenta de leitura web se disponível).
- Abency: `gtm_list_containers`, `gtm_container_overview`, `gtm_list_tags`, `gtm_audit`, `ga4_report` com o `brand_id` do cliente.

## Procedimento
1. **Mapa do que deveria existir** (do cadastro): destino do lead (WhatsApp, formulário, Lead Ads, telefone), CRM, quais eventos importam (Lead, Contact, agendamento, venda).
2. **HTML:** `py -3 scripts/bk.py rastreamento <arquivo.html>`. IDs saem mascarados. Ver alertas: Pixel duplicado, Pixel de outra conta, GTM incompleto, GA4/Pixel duplicados com GTM, Google Ads sem conversão, WhatsApp sem mensagem de origem, cliques no WhatsApp sem medição.
3. **GTM (Abency gtm_audit):** tags, acionadores, se o evento de clique no WhatsApp e o de formulário existem e disparam uma vez.
4. **Plataformas:** conversões do Google Ads (primária/secundária, contagem), eventos no Gerenciador de Eventos da Meta (qualidade de correspondência, CAPI). O que o agente não consegue ler fica como "verificar no painel" com o caminho exato.
5. **Classificar** cada achado: dado verificado, hipótese, não verificável daqui.
6. **Plano de correção** em ordem: (1) o que impede medir venda/lead; (2) duplicidade que infla número; (3) melhoria de qualidade (CAPI, parâmetros). Toda implementação é proposta para aprovação: mexer em tag, site ou conta é ação externa.

## Saída
`reports/<slug>/AAAA-MM-DD_auditoria-rastreamento.md` com: o que existe, o que falta, o que está duplicado, o que não foi verificável e o plano.

## Limites honestos
- HTML salvo não mostra tag injetada pelo GTM, CAPI nem consentimento. Teste real é com Pixel Helper / Tag Assistant no navegador.
- Conversa no WhatsApp só vira dado de funil com etiqueta ou CRM. Sem isso, o plano começa por instrumentação (heurística 5).
- IDs de Pixel/conta: não registrar completos em relatório nem no cadastro sem necessidade.
