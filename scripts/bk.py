"""Linha de comando do Beekeeper AI OS.

Uso: py -3 scripts/bk.py <comando> [opções]      Ajuda: py -3 scripts/bk.py <comando> -h

Todos os comandos são locais e de leitura, exceto os que gravam arquivo novo com --saida ou
cadastro-novo. Nenhum comando acessa rede, plataforma de anúncio ou CRM.
"""

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from beekeeper import (arte, conhecimento, conteudo, funil, gmn, google, heuristicas, leads,  # noqa: E402
                       meta, periodo, rastreamento, relatorio, revisor, seo, video)
from beekeeper.numeros import carregar_mapa, fmt_brl, fmt_data, fmt_num, ler_texto  # noqa: E402

COMANDOS = {}


def comando(nome, ajuda):
    def registrar(func):
        COMANDOS[nome] = (func, ajuda)
        return func
    return registrar


def imprimir_avisos(avisos):
    for a in avisos:
        print(f"  {a}")


def gravar(caminho, texto):
    caminho = Path(caminho)
    if caminho.exists():
        sys.exit(f"ERRO: {caminho} já existe. Não sobrescrevo: escolha outro nome.")
    caminho.parent.mkdir(parents=True, exist_ok=True)
    caminho.write_text(texto, encoding="utf-8", newline="\n")
    print(f"gravado: {caminho}")


# ---------- dados ----------

@comando("meta", "lê export(s) CSV do Meta e mostra o que foi reconhecido e os avisos")
def cmd_meta(args):
    p = argparse.ArgumentParser(prog="bk.py meta")
    p.add_argument("arquivos", nargs="+")
    p.add_argument("--decimal", choices=[",", "."])
    p.add_argument("--json", action="store_true")
    a = p.parse_args(args)
    exps = [meta.ler(c, a.decimal) for c in a.arquivos]
    exp = meta.combinar(exps) if len(exps) > 1 else exps[0]
    if a.json:
        print(json.dumps({"nivel": exp.nivel, "linhas": exp.linhas, "avisos": [str(x) for x in exp.avisos]},
                         default=str, ensure_ascii=False, indent=2))
        return 1 if exp.erros else 0
    print(f"Arquivo(s): {exp.arquivo}")
    print(f"Nível: {exp.nivel} · linhas: {len(exp.linhas)} · decimal '{exp.decimal}'")
    print(f"Colunas reconhecidas: {', '.join(exp.reconhecidas)}")
    if exp.ignoradas:
        print(f"Colunas ignoradas: {', '.join(exp.ignoradas)}")
    for r in exp.linhas:
        nome = " / ".join(r.get(c) or "" for c in meta.IDENTIDADE if r.get(c))
        print(f"  {nome}: {fmt_brl(r.get('valor_usado'))}, {fmt_num(r.get('impressoes'))} impr., "
              f"{fmt_num(r.get('resultados'))} resultados, {fmt_data(r.get('inicio'))}–{fmt_data(r.get('fim'))}")
    print("Avisos:" if exp.avisos else "Avisos: nenhum")
    imprimir_avisos(exp.avisos)
    return 1 if exp.erros else 0


def eh_sintetico(arquivos, forcar):
    return forcar or any("sintetico" in Path(a).name.lower() for a in arquivos)


def saida_relatorio(texto, destino):
    if destino:
        gravar(destino, texto)
    else:
        print(texto)


@comando("auditar-meta", "auditoria Meta a partir de export(s): heurísticas + rascunho de relatório")
def cmd_auditar_meta(args):
    p = argparse.ArgumentParser(prog="bk.py auditar-meta")
    p.add_argument("arquivos", nargs="+")
    p.add_argument("--cliente", required=True, help="nome do cliente para o cabeçalho")
    p.add_argument("--funil", help="JSON com conversas, respostas, qualificados, orcamentos, vendas, ...")
    p.add_argument("--extracao", help="data de extração do export (DD/MM/AAAA)")
    p.add_argument("--sintetico", action="store_true", help="força o selo DEMONSTRAÇÃO")
    p.add_argument("--saida", help="arquivo .md (não sobrescreve)")
    a = p.parse_args(args)
    exps = [meta.ler(c) for c in a.arquivos]
    exp = meta.combinar(exps) if len(exps) > 1 else exps[0]
    dados_funil = funil.carregar(a.funil) if a.funil else None
    if dados_funil is not None and dados_funil.get("investimento") is None and exp.linhas:
        dados_funil["investimento"] = sum(r.get("valor_usado") or 0 for r in exp.linhas)
    achados = heuristicas.auditar_meta(exp.linhas, dados_funil)
    texto = relatorio.rascunho(a.cliente, "Meta Ads", exp, achados, relatorio.COLUNAS_META,
                               relatorio.FORMULAS_META, meta.IDENTIDADE, eh_sintetico(a.arquivos, a.sintetico),
                               dados_funil, a.extracao)
    saida_relatorio(texto, a.saida)
    return 1 if exp.erros else 0


@comando("auditar-google", "auditoria Google Ads (termos/palavras-chave/campanhas) + rascunho de relatório")
def cmd_auditar_google(args):
    p = argparse.ArgumentParser(prog="bk.py auditar-google")
    p.add_argument("arquivo")
    p.add_argument("--cliente", required=True)
    p.add_argument("--extracao")
    p.add_argument("--sintetico", action="store_true")
    p.add_argument("--saida")
    a = p.parse_args(args)
    exp = google.ler(a.arquivo)
    exp.linhas.sort(key=lambda r: -(r.get("custo") or 0))  # export real traz centenas de termos sem ordem
    achados = google.auditar_termos(exp.linhas)
    texto = relatorio.rascunho(a.cliente, f"Google Ads ({exp.nivel})", exp, achados, relatorio.COLUNAS_GOOGLE,
                               relatorio.FORMULAS_GOOGLE, google.IDENTIDADE, eh_sintetico([a.arquivo], a.sintetico),
                               None, a.extracao)
    dist = google.custo_por_correspondencia(exp.linhas)
    if any(k != "não informado" for k in dist):
        texto += "\n## Anexo: custo por tipo de correspondência\n" + "\n".join(
            f"- {k}: {fmt_brl(v)} ({fmt_num(pct, 1) if pct is not None else '?'}%)" for k, (v, pct) in dist.items()) + "\n"
    saida_relatorio(texto, a.saida)
    return 1 if exp.erros else 0


@comando("rastreamento", "varre HTML salvo de uma página: Pixel, GTM, GA4, Google Ads, WhatsApp")
def cmd_rastreamento(args):
    p = argparse.ArgumentParser(prog="bk.py rastreamento")
    p.add_argument("html")
    a = p.parse_args(args)
    texto, _ = ler_texto(a.html)
    print(rastreamento.relatorio(rastreamento.varrer(texto)))
    return 0


@comando("funil", "funil real a partir de JSON (conversa → venda → receita recorrente)")
def cmd_funil(args):
    p = argparse.ArgumentParser(prog="bk.py funil")
    p.add_argument("json")
    a = p.parse_args(args)
    dados = funil.carregar(a.json)
    print(funil.markdown(funil.calcular(dados)))
    for achado in heuristicas.funil(dados):
        print(achado.markdown())
    return 0


def separar_periodos(linhas):
    """Se o export tiver exatamente dois períodos distintos, devolve (anterior, atual)."""
    periodos = sorted({(r.get("inicio"), r.get("fim")) for r in linhas if r.get("inicio")})
    if len(periodos) != 2:
        return None
    anterior, atual = periodos
    return ([r for r in linhas if (r.get("inicio"), r.get("fim")) == anterior],
            [r for r in linhas if (r.get("inicio"), r.get("fim")) == atual])


@comando("relatorio-periodo", "relatório semanal/mensal Meta: período atual x anterior, funil e leads")
def cmd_relatorio_periodo(args):
    p = argparse.ArgumentParser(prog="bk.py relatorio-periodo")
    p.add_argument("arquivos", nargs="+", help="export(s) do período atual (ou um export com os dois períodos)")
    p.add_argument("--anterior", nargs="*", default=[], help="export(s) do período anterior")
    p.add_argument("--cliente", required=True)
    p.add_argument("--por", default="campanha", choices=["campanha", "conjunto", "anuncio", "total"])
    p.add_argument("--funil")
    p.add_argument("--leads", help="CSV anonimizado de leads (Lead-001...)")
    p.add_argument("--extracao")
    p.add_argument("--sintetico", action="store_true")
    p.add_argument("--saida")
    a = p.parse_args(args)
    todos = a.arquivos + a.anterior
    exp = meta.combinar([meta.ler(c) for c in todos])
    if a.anterior:
        nomes_ant = {str(Path(x)) for x in a.anterior}
        exp_ant = meta.combinar([meta.ler(c) for c in nomes_ant])
        exp_atu = meta.combinar([meta.ler(c) for c in a.arquivos])
        anterior, atual = exp_ant.linhas, exp_atu.linhas
    else:
        partes = separar_periodos(exp.linhas)
        if partes is None:
            sys.exit("ERRO: informe --anterior, ou use um export com exatamente dois períodos distintos.")
        anterior, atual = partes
    por = None if a.por == "total" else a.por
    comparacao = periodo.markdown(periodo.comparar(atual, anterior, por))
    dados_funil = funil.carregar(a.funil) if a.funil else None
    if dados_funil is not None and dados_funil.get("investimento") is None:
        dados_funil["investimento"] = sum(r.get("valor_usado") or 0 for r in atual)
    leads_md = None
    if a.leads:
        try:
            registros, colunas, categorias = leads.ler(a.leads)
        except leads.DadoPessoal as erro:
            sys.exit(f"ERRO (LGPD): {erro}")
        leads_md = leads.markdown(leads.analisar(registros, colunas, categorias))
    texto = relatorio.periodico(a.cliente, "Meta Ads", exp, atual, anterior, comparacao,
                                eh_sintetico(todos, a.sintetico), dados_funil, leads_md, a.extracao)
    saida_relatorio(texto, a.saida)
    return 1 if exp.erros else 0


@comando("leads", "qualidade de leads (CSV anonimizado): mídia x oferta x atendimento x CRM")
def cmd_leads(args):
    p = argparse.ArgumentParser(prog="bk.py leads")
    p.add_argument("csv")
    a = p.parse_args(args)
    try:
        registros, colunas, categorias = leads.ler(a.csv)
    except leads.DadoPessoal as erro:
        sys.exit(f"ERRO (LGPD): {erro}")
    print(leads.markdown(leads.analisar(registros, colunas, categorias)))
    return 0


# ---------- revisão ----------

@comando("revisar", "revisão de peça/relatório: compliance (matriz), estilo, isolamento, LGPD")
def cmd_revisar(args):
    p = argparse.ArgumentParser(prog="bk.py revisar")
    p.add_argument("arquivo")
    p.add_argument("--cliente", required=True, help="slug")
    p.add_argument("--tipo", default="geral", choices=revisor_tipos())
    p.add_argument("--checklist", action="store_true", help="lista as regras da matriz para conferência manual")
    p.add_argument("--roteiro", help="com --tipo legenda: roteiro do vídeo, para checar repetição")
    a = p.parse_args(args)
    texto, _ = ler_texto(a.arquivo)
    ocorrencias = revisor.revisar(texto, a.cliente, a.tipo)
    if a.tipo in conteudo.VALIDADORES:
        ocorrencias += conteudo.VALIDADORES[a.tipo](texto)
    if a.roteiro:
        ocorrencias += conteudo.repeticao(texto, ler_texto(a.roteiro)[0])
    for o in sorted(ocorrencias, key=lambda o: (o.nivel != "erro", o.linha)):
        print(f"  {o}")
    erros = sum(o.nivel == "erro" for o in ocorrencias)
    print(f"{erros} erro(s), {len(ocorrencias) - erros} alerta(s). "
          + ("REPROVADO: corrigir antes de entregar." if erros else "Sem erro automático: revisar os alertas e o checklist."))
    if a.checklist:
        print("\nChecklist manual (compliance-matrix):")
        for titulo, regra in revisor.checklist(a.cliente):
            print(f"  [{titulo}] {regra}")
    return 1 if erros else 0


def revisor_tipos():
    return carregar_mapa("revisao.json")["tipos_peca"]


# ---------- arte ----------

@comando("arte-montar", "monta HTML de arte a partir de modelo em templates/arte e dados JSON")
def cmd_arte_montar(args):
    p = argparse.ArgumentParser(prog="bk.py arte-montar")
    p.add_argument("dados", help="JSON com os campos do modelo (cores do marca.md do cliente)")
    p.add_argument("--modelo", default="post-texto")
    p.add_argument("--formato", default="feed", choices=list(arte.FORMATOS))
    p.add_argument("--saida", required=True, help="arquivo .html")
    a = p.parse_args(args)
    with open(a.dados, encoding="utf-8") as f:
        dados = json.load(f)
    try:
        texto = arte.montar(a.modelo, a.formato, dados)
    except (arte.ErroArte, FileNotFoundError) as erro:
        sys.exit(f"ERRO: {erro}")
    gravar(a.saida, texto)
    return 0


@comando("arte-render", "renderiza HTML em PNG no tamanho exato do formato (Edge headless)")
def cmd_arte_render(args):
    p = argparse.ArgumentParser(prog="bk.py arte-render")
    p.add_argument("html")
    p.add_argument("--formato", default="feed", choices=list(arte.FORMATOS))
    p.add_argument("--saida", required=True, help="arquivo .png (nome SEO: hífen, sem acento, sufixo de cidade)")
    p.add_argument("--cidade")
    a = p.parse_args(args)
    try:
        saida = arte.renderizar(a.html, a.formato, a.saida)
    except arte.ErroArte as erro:
        sys.exit(f"ERRO: {erro}")
    print(f"gravado: {saida}")
    return imprimir_verificacao(arte.verificar(saida, a.formato, a.cidade))


@comando("arte-verificar", "confere pixels, peso e nome SEO de PNG/JPEG para um formato Meta")
def cmd_arte_verificar(args):
    p = argparse.ArgumentParser(prog="bk.py arte-verificar")
    p.add_argument("imagem")
    p.add_argument("--formato", required=True, choices=list(arte.FORMATOS))
    p.add_argument("--cidade")
    a = p.parse_args(args)
    return imprimir_verificacao(arte.verificar(a.imagem, a.formato, a.cidade))


def imprimir_verificacao(problemas):
    for nivel, msg in problemas:
        print(f"  [{nivel}] {msg}")
    erros = sum(n == "erro" for n, _ in problemas)
    print("OK: pixels e peso dentro do formato." if not problemas else f"{erros} erro(s), {len(problemas) - erros} alerta(s).")
    return 1 if erros else 0


@comando("nome-arquivo", "nome de arquivo SEO: hífen, sem acento, sufixo de cidade")
def cmd_nome_arquivo(args):
    p = argparse.ArgumentParser(prog="bk.py nome-arquivo")
    p.add_argument("descricao")
    p.add_argument("--cidade", required=True)
    p.add_argument("--ext", required=True)
    a = p.parse_args(args)
    print(seo.nome_arquivo(a.descricao, a.cidade, a.ext))
    return 0


# ---------- SEO ----------

@comando("seo-pagina", "auditoria factual de HTML salvo: title, meta, H1, alt, canonical, noindex, schema, NAP")
def cmd_seo_pagina(args):
    p = argparse.ArgumentParser(prog="bk.py seo-pagina")
    p.add_argument("html")
    p.add_argument("--nap", help="JSON {nome, telefone, endereco} do cadastro do cliente")
    p.add_argument("--cidade")
    a = p.parse_args(args)
    nap = None
    if a.nap:
        with open(a.nap, encoding="utf-8") as f:
            nap = json.load(f)
    problemas, pagina = seo.auditar_pagina(ler_texto(a.html)[0], nap, a.cidade)
    print(f"title: {pagina.title or 'ausente'}")
    print(f"description: {pagina.description or 'ausente'}")
    print(f"títulos: {', '.join(f'H{n}' for n, _ in pagina.headings) or 'nenhum'}")
    print(f"schema: {', '.join(seo.tipos_schema(pagina)) or 'nenhum'}")
    return imprimir_verificacao(problemas)


@comando("schema-local", "gera JSON-LD LocalBusiness (e FAQPage) a partir de JSON com dados do cadastro")
def cmd_schema_local(args):
    p = argparse.ArgumentParser(prog="bk.py schema-local")
    p.add_argument("json", help="{nome, tipo, telefone, url, rua, bairro, cidade, uf, cep, ...; faq: [[p, r], ...]}")
    a = p.parse_args(args)
    with open(a.json, encoding="utf-8") as f:
        dados = json.load(f)
    try:
        print(seo.bloco_jsonld(seo.schema_local(dados)))
        if dados.get("faq"):
            print(seo.bloco_jsonld(seo.schema_faq(dados["faq"])))
    except seo.ErroSchema as erro:
        sys.exit(f"ERRO: {erro}")
    return 0


# ---------- GMN ----------

@comando("gmn-post", "valida post de GMN: AEO, sem hashtag, CTA WhatsApp, endereço, site, localização")
def cmd_gmn_post(args):
    p = argparse.ArgumentParser(prog="bk.py gmn-post")
    p.add_argument("arquivo")
    p.add_argument("--cliente", required=True)
    p.add_argument("--endereco", help="endereço completo como está no cadastro")
    p.add_argument("--site")
    p.add_argument("--cidade")
    p.add_argument("--bairro")
    a = p.parse_args(args)
    texto = ler_texto(a.arquivo)[0]
    ocorrencias = revisor.revisar(texto, a.cliente, "gmn") + gmn.validar_post(texto, a.endereco, a.site, a.cidade,
                                                                              a.bairro)
    vistos = set()
    for o in sorted(ocorrencias, key=lambda o: (o.nivel != "erro", o.linha)):
        if str(o) not in vistos:
            vistos.add(str(o))
            print(f"  {o}")
    erros = sum(o.nivel == "erro" for o in ocorrencias)
    print(f"{len(texto.strip())} caracteres. " + ("REPROVADO." if erros else "Sem erro automático."))
    return 1 if erros else 0


@comando("gmn-produto", "valida título (até 58 caracteres) e descrição de produto do GMN")
def cmd_gmn_produto(args):
    p = argparse.ArgumentParser(prog="bk.py gmn-produto")
    p.add_argument("titulo")
    p.add_argument("--descricao", default="")
    a = p.parse_args(args)
    ocorrencias = gmn.validar_produto(a.titulo, a.descricao)
    for o in ocorrencias:
        print(f"  {o}")
    print(f"título: {len(a.titulo)} caracteres. " + ("REPROVADO." if ocorrencias else "OK."))
    return 1 if ocorrencias else 0


@comando("gmn-avaliacoes", "resumo de avaliações (JSON sem nome de autor): média, pendentes, temas negativos")
def cmd_gmn_avaliacoes(args):
    p = argparse.ArgumentParser(prog="bk.py gmn-avaliacoes")
    p.add_argument("json")
    a = p.parse_args(args)
    with open(a.json, encoding="utf-8") as f:
        r = gmn.resumo_avaliacoes(json.load(f))
    print(f"Avaliações: {r['total']} · média {fmt_num(r['media'], 2)} · respondidas {r['respondidas']}")
    print("Distribuição: " + ", ".join(f"{n}★ {q}" for n, q in r["distribuicao"].items()))
    print(f"Sem resposta há mais de {gmn.LIMITES['dias_sem_resposta']} dias: {len(r['pendentes'])}")
    if r["temas_negativos"]:
        print("Palavras frequentes em notas até 3: " + ", ".join(f"{p} ({q})" for p, q in r["temas_negativos"]))
    return 0


# ---------- vídeo ----------

@comando("srt", "legenda SRT com tempo ESTIMADO a partir do roteiro (5 partes) ou texto corrido")
def cmd_srt(args):
    p = argparse.ArgumentParser(prog="bk.py srt")
    p.add_argument("roteiro")
    p.add_argument("--wps", type=float, help="palavras por segundo (padrão 2,5)")
    p.add_argument("--saida", required=True, help="arquivo .srt")
    a = p.parse_args(args)
    legendas = video.srt_de_texto(video.fala_do_roteiro(ler_texto(a.roteiro)[0]), a.wps)
    gravar(a.saida, video.para_srt(legendas))
    print(f"{len(legendas)} legendas, duração estimada {legendas[-1].fim:.1f} s. Tempos ESTIMADOS: "
          "ajustar com o vídeo real.")
    return imprimir_verificacao(video.validar_srt(legendas))


@comando("srt-verificar", "confere SRT: sequência, sobreposição, linhas, caracteres por segundo")
def cmd_srt_verificar(args):
    p = argparse.ArgumentParser(prog="bk.py srt-verificar")
    p.add_argument("srt")
    a = p.parse_args(args)
    try:
        legendas = video.ler_srt(ler_texto(a.srt)[0])
    except ValueError as erro:
        sys.exit(f"ERRO: {erro}")
    return imprimir_verificacao(video.validar_srt(legendas))


@comando("ffmpeg-plano", "gera (sem executar) comandos ffmpeg: reenquadrar, legendar, logo, loudnorm")
def cmd_ffmpeg_plano(args):
    p = argparse.ArgumentParser(prog="bk.py ffmpeg-plano")
    p.add_argument("entrada")
    p.add_argument("--saida-base", required=True, help="caminho sem extensão; o formato vira sufixo")
    p.add_argument("--formatos", nargs="+", default=["9:16", "4:5"], choices=list(video.FORMATOS_VIDEO))
    p.add_argument("--legenda")
    p.add_argument("--logo")
    p.add_argument("--sem-loudnorm", action="store_true")
    a = p.parse_args(args)
    print("# ffmpeg não instalado neste computador: comandos para revisão e execução manual (aprovação do Jonas).")
    for formato in a.formatos:
        print(video.plano_ffmpeg(a.entrada, a.saida_base, formato, a.legenda, a.logo, not a.sem_loudnorm))
    return 0


# ---------- conhecimento ----------

@comando("triagem", "triagem do inbox; sem --cliente só lê nomes de arquivo (isolamento)")
def cmd_triagem(args):
    p = argparse.ArgumentParser(prog="bk.py triagem")
    p.add_argument("--cliente", help="slug: abre e analisa só os arquivos deste cliente")
    p.add_argument("--pasta", help="padrão: inbox/")
    a = p.parse_args(args)
    itens = conhecimento.triagem(a.pasta, a.cliente)
    if not itens:
        print("Inbox vazio" + (f" para '{a.cliente}'." if a.cliente else "."))
        return 0
    for it in itens:
        print(f"\n{it.arquivo}")
        print(f"  cliente: {it.slug or '?'} · tipo: {it.tipo or '?'} · data: {it.data or '?'}")
        for x in it.problemas:
            print(f"  PROBLEMA: {x}")
        for x in it.alertas:
            print(f"  ALERTA: {x}")
        for x in it.detalhes:
            print(f"  {x}")
        print(f"  destino: {it.destino}")
        if a.cliente and not it.problemas:
            print(f"  linha para fontes.md: {conhecimento.linha_fontes(it)}")
    return 0


@comando("cadastro-checar", "confere o cadastro de um cliente (obrigatórios, status, dado pessoal)")
def cmd_cadastro_checar(args):
    p = argparse.ArgumentParser(prog="bk.py cadastro-checar")
    p.add_argument("slug")
    a = p.parse_args(args)
    problemas = conhecimento.checar_cadastro(a.slug)
    for x in problemas:
        print(f"  {x}")
    print(f"{a.slug}: {len(problemas)} problema(s).")
    return 1 if problemas else 0


@comando("cadastro-novo", "cria knowledge/clients/<slug>/ a partir do _TEMPLATE (não sobrescreve)")
def cmd_cadastro_novo(args):
    p = argparse.ArgumentParser(prog="bk.py cadastro-novo")
    p.add_argument("slug")
    p.add_argument("nome")
    a = p.parse_args(args)
    try:
        pasta = conhecimento.novo_cliente(a.slug, a.nome)
    except (ValueError, FileExistsError) as erro:
        sys.exit(f"ERRO: {erro}")
    print(f"criado: {pasta} (perfil.md, fontes.md). Falta: INDEX, compliance-matrix (com aprovação), "
          "grupo de concorrentes no CLAUDE.md se for o caso.")
    return 0


@comando("isolamento", "analisa logs/isolamento.jsonl: sessões que tocaram mais de um cliente")
def cmd_isolamento(args):
    p = argparse.ArgumentParser(prog="bk.py isolamento")
    p.add_argument("--sessao")
    p.add_argument("--log")
    a = p.parse_args(args)
    if a.sessao:
        slugs = conhecimento.resumo_sessao(a.sessao, a.log)
        print(f"sessão {a.sessao}: clientes tocados = {', '.join(sorted(slugs)) or 'nenhum'}")
    achados = conhecimento.analisar_isolamento(a.log, a.sessao)
    for s, slugs, grave, regs in achados:
        print(f"{'GRAVE' if grave else 'ATENÇÃO'} sessão {s or '?'}: {', '.join(slugs)} ({len(regs)} acesso(s))")
    if not achados:
        print("Nenhuma sessão tocou mais de um cliente.")
    return 1 if any(g for _, _, g, _ in achados) else 0


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if not argv or argv[0] in ("-h", "--help") or argv[0] not in COMANDOS:
        print(__doc__)
        for nome, (_, ajuda) in COMANDOS.items():
            print(f"  {nome:<18} {ajuda}")
        return 0 if not argv or argv[0] in ("-h", "--help") else 2
    func, _ = COMANDOS[argv[0]]
    return func(argv[1:]) or 0


if __name__ == "__main__":
    sys.exit(main())
