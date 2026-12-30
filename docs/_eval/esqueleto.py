#!/usr/bin/env python3
"""Cria as notas que ainda não existem, com front matter e seções vazias, e a lista de âncoras das fontes."""
import urllib.parse
from score import DOCS, FONTES, AQUI, SPEC, ancoras, ler, re, slug

AE = "(a escrever)"


def cria(rel, texto):
    f = DOCS / rel
    if not f.exists():
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(texto.rstrip() + "\n", encoding="utf-8")


def sec(nomes):
    return "\n".join(f"## {n}\n\n{AE}\n" for n in nomes)


for h, e in SPEC["hubs"].items():
    d, f = h.split("/")
    cria(f"{h}/{f}.md", f'---\ntype: hub\ndominio: {d}\nfuncionalidade: {f}\ntitulo: "{e["nome"]}"\nresumo: ""\npalavras_chave: []\n---\n\n# {e["nome"]}\n\n'
         f"[Índice](../../index.md) · domínio [{d}](../{d}.md)\n\n" + sec(SPEC["secoes_hub"]))
for d in SPEC["dominios"]:
    cria(f"{d}/{d}.md", f"---\ntype: dominio\ndominio: {d}\n---\n\n# {d.capitalize()}\n\n[Índice](../index.md)\n\n" + sec(SPEC["secoes_dominio"]))
for f, n in SPEC["fluxos"].items():
    cria(f"fluxos/{f}.md", f"---\ntype: fluxo\nid: {f}\n---\n\n# {n}\n\n[Fluxos](index.md)\n\n" + sec(SPEC["secoes_fluxo"]))
cria("fluxos/index.md", f"---\ntype: indice\n---\n\n# Fluxos\n\n{AE}\n")
cria("telas/index.md", f"---\ntype: indice\n---\n\n# Telas\n\n{AE}\n")
cria("index.md", "---\ntype: indice\n---\n\n# SesiLab — wiki do projeto\n\n" + sec(SPEC["secoes_index"]))
cria("fluxo-de-trabalho.md", "---\ntype: guia\n---\n\n# Fluxo de trabalho\n\n[Índice](index.md)\n\n" + sec(SPEC["secoes_trabalho"]))
for n, t in (("banco-de-dados", "Banco de dados"), ("glossario", "Glossário"), ("casos-de-uso", "Casos de uso")):
    cria(f"{n}.md", f"---\ntype: referencia\n---\n\n# {t}\n\n[Índice](index.md)\n\n{AE}\n")

linhas = ["# Âncoras das fontes", "", "Caminhos a partir de `docs/`. Num hub (`docs/<dominio>/<func>/`), ponha `../../` antes.", ""]
for f in FONTES:
    t = ler(DOCS / f)
    ok = ancoras(t)
    for x in re.findall(r"^#{2,3} (.+)$", t, re.M):
        if slug(x) in ok and (f != "historia-de-usuario.md" or x.startswith("HU")):
            linhas.append(f"- {x} → `{urllib.parse.quote(f)}#{slug(x)}`")
(AQUI / "ancoras.md").write_text("\n".join(linhas) + "\n", encoding="utf-8")
