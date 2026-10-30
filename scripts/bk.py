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

from beekeeper import conhecimento, meta  # noqa: E402
from beekeeper.numeros import fmt_brl, fmt_data, fmt_num  # noqa: E402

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
