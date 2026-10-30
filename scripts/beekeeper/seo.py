"""SEO de site e arquivos: nome de arquivo SEO (playbook estilo-conteudo)."""

import re
import unicodedata

NOME_SEO = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*\.[a-z0-9]+$")


def sem_acento(texto):
    return unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode("ascii")


def slug(texto):
    t = sem_acento(texto).lower()
    t = re.sub(r"[^a-z0-9]+", "-", t)
    return t.strip("-")


def nome_arquivo(descricao, cidade, extensao):
    """'Alinhamento 3D', 'Goiânia', 'jpg' → 'alinhamento-3d-goiania.jpg'."""
    base = slug(descricao)
    sufixo = slug(cidade)
    if not base.endswith(sufixo):
        base = f"{base}-{sufixo}"
    return f"{base}.{extensao.lower().lstrip('.')}"


def checar_nome_arquivo(nome, cidade=None):
    problemas = []
    if not NOME_SEO.match(nome):
        problemas.append(f"nome '{nome}' fora do padrão SEO: minúsculas, hífen, sem acento nem espaço")
    if cidade and not nome.rsplit(".", 1)[0].endswith(slug(cidade)):
        problemas.append(f"nome sem sufixo de cidade '-{slug(cidade)}'")
    return problemas
