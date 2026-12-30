#!/usr/bin/env python3
"""Nota da wiki em docs/ (0 a 100, maior é melhor). Só biblioteca padrão, sem modelo de IA.

  python3 docs/_eval/score.py                 nota geral e portões
  python3 docs/_eval/score.py estoque/        só as notas cujo caminho começa assim, com o que falta
  python3 docs/_eval/score.py --json          {"score", "portoes", "notas"}

Portões (qualquer um reprova a edição): fontes originais intactas, nenhum id inventado,
nenhum trecho «…» que não esteja nas fontes, nenhum link quebrado.
"""
import hashlib
import json
import os
import re
import subprocess
import sys
import unicodedata
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = Path(os.environ.get("WIKI_RAIZ") or (AQUI.parent.parent if AQUI.parent.name == "docs" else Path.cwd()))
DOCS = RAIZ / "docs"
SPEC = json.loads((AQUI / "spec.json").read_text(encoding="utf-8"))
REVISAO = ["banco", "penpot", "arquivo"]   # onde ficaram os arquivos da revisão de 23/12/2026
FONTES = ["arquitetura.md", "decisoes.md", "design-system.md", "historia-de-usuario.md", "reuniao-2026-10-13.md",
          "resumo-da-reuniao-projeto-sesilab.md"]
VAZIAS = set("para como quando pelo pela pelos pelas esta este deve devem sera cada mais todo toda todos todas com sem "
             "uma que nao sao seu sua seus suas entre sobre ainda apenas".split())


def ler(p):
    return p.read_text(encoding="utf-8")


def plano(s):
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if unicodedata.category(c) != "Mn").lower()
    s = re.sub(r"\]\([^)]*\)", "]", s)
    return re.sub(r"\s+", " ", re.sub(r"[^\w#]+", " ", s)).strip()


def palavras(s):
    return {w for w in plano(s).split() if (len(w) > 3 or any(c.isdigit() for c in w)) and w not in VAZIAS}


def slug(t):
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t).strip().lower().replace("`", "").replace("*", "")
    return re.sub(r"[^\w\- ]", "", t).replace(" ", "-")


def ancoras(texto):
    vistos, saida = {}, set(re.findall(r'<a id="([^"]+)"', texto))
    for t in re.findall(r"^#{1,6} (.+)$", re.sub(r"```.*?```", "", texto, flags=re.S), re.M):
        s = slug(t)
        n = vistos.get(s, 0)
        vistos[s] = n + 1
        saida.add(f"{s}-{n}" if n else s)
    return saida


def secoes(texto):
    partes = re.split(r"^## (.+)$", texto, flags=re.M)
    return {partes[i].strip(): partes[i + 1].strip() for i in range(1, len(partes), 2)}


def frente(texto):
    m = re.match(r"---\n(.*?)\n---\n", texto, re.S)
    return dict(re.findall(r"^(\w+): *(.*)$", m[1], re.M)) if m else {}


def linhas_tabela(texto):
    ls = [l for l in texto.splitlines() if l.startswith("|") and not re.match(r"^\|[\s:|-]+\|$", l)]
    return [[c.strip() for c in re.split(r"(?<!\\)\|", l)[1:-1]] for l in ls]


def blocos(texto):
    return [palavras(b) for b in re.split(r"\n(?=[|\-\d*#])|\n\n", texto) if b.strip()]


def coberto(frase, bls, corte):
    p = palavras(frase)
    return not p or max((len(p & b) / len(p) for b in bls), default=0) >= corte


def fontes_texto():
    t = "\n".join(ler(DOCS / f) for f in FONTES)
    t += "\n" + ler(DOCS / "banco/banco-de-dados.sql") + "\n" + ler(DOCS / "banco/banco-de-dados-campos.md")
    t += "\n" + ler(DOCS / "penpot/auditoria-penpot.md") + "\n" + ler(DOCS / "penpot/design-system-penpot.md") + "\n" + ler(AQUI / "penpot-telas.md")
    return t + "\n" + ler(AQUI / "issues.md") + "\n" + ler(RAIZ / "README.md")


BRUTO = fontes_texto()
PLANO = " " + plano(BRUTO) + " "
HIST = secoes(ler(DOCS / "historia-de-usuario.md"))
HUS = {k.split(" ")[0]: v for k, v in HIST.items()}
DEC = secoes(ler(DOCS / "decisoes.md"))
DECIDIDO = [" ".join(r[:2]) for r in linhas_tabela(DEC["2. Decidido: não desfazer"])[1:]]
ABERTO = [" ".join(r[:1]) for r in linhas_tabela(DEC["3. Em aberto: não inventar"])[1:]]
SQL = ler(DOCS / "banco/banco-de-dados.sql")
TELA = {m[1]: m[2] for m in re.finditer(r"^- \*\*(T\d\d) (.+(?:\n  +.+)*)", ler(AQUI / "issues.md"), re.M)}
ISSUES = set(re.findall(r"^# Issue #(\d+)", ler(AQUI / "issues.md"), re.M))
IDS = set(re.findall(r"\b(?:HU\d\d|T\d\d)\b", BRUTO))


def colunas(tab):
    corpo = re.search(rf"CREATE TABLE {tab} \((.*?)\n\);", SQL, re.S)
    return [c for c in re.findall(r"^  +(\w+) ", corpo[1], re.M) if c.islower()] if corpo else []


FAMILIAS = sorted({re.sub(r" · (Desktop|Mobile|Tablet).*", "", x) for x in re.findall(r"^## (.+)$", ler(AQUI / "penpot-telas.md"), re.M)})


def familias(h):
    return [f for f in FAMILIAS if re.search(SPEC["hubs"][h]["penpot"], f)]


TABELAS = re.findall(r"CREATE TABLE (\w+)", SQL)


def excertos(texto):
    return re.findall(r"«([^»]+)»", texto)


def excerto_ok(e):
    partes = [plano(x) for x in re.split(r"\[?…\]?|\[\.\.\.\]", e)]
    return all(f" {p} " in PLANO for p in partes if p) and len(plano(e).split()) >= 3


# ---------- verificações por nota: lista de (peso, fração, o que falta) ----------

def tem_secoes(sec, nomes, minimo=40):
    falta = [n for n in nomes if len(sec.get(n, "")) < minimo or "(a escrever)" in sec.get(n, "")]
    ordem = [s for s in sec if s in nomes] == [n for n in nomes if n in sec]
    return (1 - len(falta) / len(nomes)) * (1 if ordem else 0.7), f"seções vazias ou ausentes: {falta}" if falta else "seções fora de ordem"


def hub(chave, t):
    e, sec, fm, bl = SPEC["hubs"][chave], secoes(t), frente(t), blocos(t)
    dom = SPEC["dominios"][chave.split("/")[0]]
    c = []
    fr = [k for k in ("type", "dominio", "funcionalidade", "titulo", "resumo", "palavras_chave") if len(fm.get(k, "").strip('"[] ')) < 3]
    c.append((5, 1 - len(fr) / 6, f"front matter sem {fr}"))
    c.append((15, *tem_secoes(sec, SPEC["secoes_hub"])))
    regras = [r for r in linhas_tabela(sec.get("Regras", "")) if re.search(rf'<a id="rn-{dom.lower()}-[a-z0-9-]*\d+"></a>RN-{dom}-', r[0])]
    alvo = max(5, min(14, 5 * len(e["hu"]) + 2))
    c.append((8, min(1, len(regras) / alvo), f"{len(regras)} regras com âncora; o alvo é {alvo}"))
    boas = [r for r in regras if any(excerto_ok(x) for x in excertos(" ".join(r))) and re.search(r"\]\([^)]+\)", r[-1])]
    c.append((17, len(boas) / max(len(regras), alvo * 0.7), "regra sem link de fonte ou sem «trecho literal»: "
              + ", ".join(re.sub("<[^>]+>", "", r[0]) for r in regras if r not in boas)[:200]))
    crit = [x for h in e["hu"] for x in re.findall(r"^- \[ \] (.+)$", HUS[h], re.M) if not re.search("(responsividade|acessibilidade) deve", x)]
    crit += [TELA[x] for x in e["t"] if x in TELA and not e["hu"]]
    falta = [x for x in crit if not coberto(x, bl, 0.6 if e["hu"] else 0.35)]
    c.append((20, 1 - len(falta) / max(1, len(crit)), "critérios das fontes ainda não cobertos: " + " // ".join(falta)[:900]))
    falta = [DECIDIDO[i] for i in e["dec"] if not coberto(DECIDIDO[i], blocos(sec.get("Regras", "")), 0.5)]
    c.append((8, 1 - len(falta) / max(1, len(e["dec"])), "decisões (decisoes.md §2) ausentes de Regras: " + " // ".join(falta)))
    falta = [ABERTO[i] for i in e["aberto"] if not coberto(ABERTO[i], blocos(sec.get("Em aberto", "")), 0.5)]
    c.append((8, 1 - len(falta) / max(1, len(e["aberto"])), "questões (decisoes.md §3) ausentes de Em aberto: " + " // ".join(falta)))
    cols = [(tb, k) for tb in e["tab"] for k in colunas(tb)]
    falta = [f"{a}.{b}" for a, b in cols if f"`{b}`" not in sec.get("Dados", "") and f"`{a}.{b}`" not in t]
    c.append((9, 1 - len(falta) / max(1, len(cols)), f"colunas do SQL ausentes de Dados: {falta[:30]}"))
    fam = familias(chave)
    falta = [f for f in fam if f"`{f}`" not in sec.get("Telas", "")]
    c.append((10, 1 - len(falta) / max(1, len(fam)), f"telas do Penpot ausentes de Telas (nome exato entre crases): {falta}"))
    ids = [x for x in e["hu"] + e["t"] if x not in t] + [f"#{n}" for n in e["issue"] if f"issues/{n})" not in t]
    c.append((5, 1 - len(ids) / max(1, len(e["hu"] + e["t"] + e["issue"])), f"ids ou links de issue ausentes: {ids}"))
    c.append((5, min(1, 13000 / max(1, len(t.encode()))), "nota longa demais: passe de 13 KB para menos"))
    return c


def dominio(d, t):
    sec, fs = secoes(t), [k.split("/")[1] for k in SPEC["hubs"] if k.startswith(d + "/")]
    falta = [f for f in fs if f"]({f}/{f}.md" not in t]
    falta_c = [f for f in fs if f"]({f}/{f}.md" not in sec.get("Comece aqui", "")]
    return [(10, 1 if frente(t).get("type") == "dominio" else 0, "front matter type: dominio"), (40, *tem_secoes(sec, SPEC["secoes_dominio"], 150)),
            (30, 1 - len(falta) / len(fs), f"sem link para {falta}"), (20, 1 - len(falta_c) / len(fs), f"Comece aqui não leva a {falta_c}")]


def liga_hubs(t, pre=""):
    falta = [h for h in SPEC["hubs"] if f"]({pre}{h}/{h.split('/')[1]}.md" not in t]
    return 1 - len(falta) / len(SPEC["hubs"]), f"sem link para {falta}"


def indice(t):
    sec = secoes(t)
    rot = linhas_tabela(sec.get("Que documento abrir", ""))[1:]
    rot = [r for r in rot if len(r) >= 3 and "](" in r[1]]
    fun = linhas_tabela(sec.get("Funcionalidades", ""))
    comp = [r for r in fun if re.search(r"\]\(\w+/[\w-]+/", r[0]) and len(r) >= 3 and all(len(x) > 14 for x in r[1:3])]
    outras = ["decisoes.md", "issues.md", "fluxo-de-trabalho.md", "glossario.md", "casos-de-uso.md", "telas/index.md", "fluxos/index.md",
              "banco-de-dados.md", "arquitetura.md", "design-system.md", "historia-de-usuario.md"]
    falta = [o for o in outras if f"]({o}" not in t]
    return [(25, *tem_secoes(sec, SPEC["secoes_index"], 100)), (25, *liga_hubs(t)), (20, min(1, len(rot) / 14), f"{len(rot)} linhas de rota; o alvo é 14"),
            (15, min(1, len(comp) / len(SPEC["hubs"])), "linhas de Funcionalidades: link | o que cobre | pergunte sobre"),
            (10, 1 - len(falta) / len(outras), f"sem link para {falta}"), (5, min(1, 15000 / max(1, len(t.encode()))), "acima de 15 KB")]


def telas(t):
    ts = [x for x in sorted(TELA)]
    ls = {m[1].upper(): r for r in linhas_tabela(t) if (m := re.search(r'<a id="(t\d\d)"', r[0]))}
    dono = {x: h for h, e in SPEC["hubs"].items() for x in e["t"]}
    falta = [x for x in ts if x not in ls]
    sem = [x for x in ls if dono.get(x) and not any(f"{h}/" in " ".join(ls[x]) for h, e in SPEC["hubs"].items() if x in e["t"])]
    return [(60, 1 - len(falta) / len(ts), f"telas sem linha com âncora: {falta}"), (40, (1 - len(sem) / len(ts)) if ls else 0, f"telas sem link para o hub dono: {sem}")]


def banco(t):
    ls = [" ".join(r) for r in linhas_tabela(t)]
    falta = [x for x in TABELAS if not any(f"`{x}`" in l and "](" in l and ".md" in l for l in ls)]
    diag = len(set(re.findall(r"banco/diagrams/(\d\d)-[\w-]+\.svg", t)))
    return [(75, 1 - len(falta) / len(TABELAS), f"tabelas sem linha com link para o hub: {falta}"), (25, min(1, diag / 6), f"{diag} de 6 diagramas da revisão ligados")]


def glossario(t):
    ls = [r for r in linhas_tabela(t)[1:] if len(r) >= 3]
    boas = [r for r in ls if "](" in r[-1] and any(excerto_ok(e) for e in excertos(" ".join(r)))]
    return [(50, min(1, len(ls) / 22), f"{len(ls)} termos; o alvo é 22"), (50, min(1, len(boas) / 22), "cada termo: Termo | Significado | Não confundir | Fonte com link e «trecho literal»")]


def casos(t):
    ls = [" ".join(r) for r in linhas_tabela(t)]
    falta = [h for h in HUS if not any(h in l and re.search(r"\]\(\w+/[\w-]+/[\w-]+\.md", l) for l in ls)]
    ators = [a for a in ("Administrador", "Controlador", "Participante") if a not in t]
    return [(70, 1 - len(falta) / len(HUS), f"histórias sem linha com link para o hub: {falta}"), (30, 1 - len(ators) / 3, f"atores ausentes: {ators}")]


def pagina_issues(t):
    ls = linhas_tabela(t)
    vistas = [n for r in ls for n in re.findall(r'^<a id="i(\d+)"></a>', r[0])]
    falta = sorted(ISSUES - set(vistas), key=int)
    prem = [f"P{i}" for i in range(1, 16) if not any(f'<a id="p{i}"></a>' in r[0] and ".md" in r[-1] for r in ls)]
    regra = [r for r in linhas_tabela(secoes(t).get("Issues com regra de negócio", ""))[1:] if len(r) >= 5]
    boas = [r for r in regra if any(excerto_ok(x) for x in excertos(r[2])) and re.match(r"(Em vigor|Mudou em parte|Substituída|Em aberto)", r[3]) and ".md" in r[4]]
    return [(40, (1 - len(falta) / len(ISSUES)) * (len(vistas) == len(set(vistas))), f"issues sem linha (ou repetidas): {falta}"),
            (25, 1 - len(prem) / 15, f"premissas sem linha com âncora e link: {prem}"),
            (35, len(boas) / max(1, len(regra)), "linhas sem trecho literal, situação ou link: " + ", ".join(re.sub("<[^>]+>|\\(.*?\\)", "", r[0]) for r in regra if r not in boas))]


def trabalho(t):
    return [(70, *tem_secoes(secoes(t), SPEC["secoes_trabalho"], 200)), (15, "verificar_decisoes.py" in t, "cite scripts/verificar_decisoes.py"),
            (15, "_eval/score.py" in t, "cite docs/_eval/score.py")]


CACHE = {}


def diagrama_ok(src):
    k = hashlib.sha1(src.encode()).hexdigest()
    if k not in CACHE:
        try:
            r = subprocess.run(["plantuml", "-pipe", "-syntax"], input=src, capture_output=True, text=True, timeout=60)
            CACHE[k] = r.returncode == 0 and "ERROR" not in r.stdout
        except (OSError, subprocess.TimeoutExpired):
            CACHE[k] = "@startuml" in src and "@enduml" in src
    return CACHE[k]


def fluxo(t):
    m = re.search(r"```plantuml\n(.*?)```", t, re.S)
    ps = [r for r in linhas_tabela(secoes(t).get("Passos", ""))[1:] if len(r) >= 3]
    boas = [r for r in ps if "](" in " ".join(r)]
    return [(30, *tem_secoes(secoes(t), SPEC["secoes_fluxo"], 30)), (10, frente(t).get("type") == "fluxo", "front matter type: fluxo"),
            (30, min(1, len(boas) / 5), "Passos: tabela # | Passo | Tela | Regra, com link para tela e hub, 5 linhas ou mais"),
            (30, bool(m) and len(m[1]) > 200 and diagrama_ok(m[1]), "bloco ```plantuml ausente ou com erro de sintaxe")]


def indice_fluxos(t):
    falta = [f for f in SPEC["fluxos"] if f"]({f}.md" not in t]
    return [(100, 1 - len(falta) / len(SPEC["fluxos"]), f"sem linha para {falta}")]


def notas():
    n = {f"{h}/{h.split('/')[1]}.md": (3, lambda t, h=h: hub(h, t)) for h in SPEC["hubs"]}
    n |= {f"{d}/{d}.md": (2, lambda t, d=d: dominio(d, t)) for d in SPEC["dominios"]}
    n |= {f"fluxos/{f}.md": (1.5, fluxo) for f in SPEC["fluxos"]}
    n |= {"index.md": (6, indice), "telas/index.md": (3, telas), "banco-de-dados.md": (3, banco), "glossario.md": (3, glossario), "issues.md": (3, pagina_issues),
          "casos-de-uso.md": (3, casos), "fluxo-de-trabalho.md": (3, trabalho), "fluxos/index.md": (1, indice_fluxos)}
    return n


# ---------- portões ----------

def portoes(prefixos):
    p = {}
    h = hashlib.sha256()
    for f in sorted([DOCS / x for x in FONTES if x != "decisoes.md"] + [x for d in REVISAO for x in (DOCS / d).rglob("*") if x.is_file() and not x.name.startswith("brief-uc")]):
        h.update(f.name.encode() + f.read_bytes())
    fixo = (AQUI / "fontes.sha256")
    if fixo.exists() and ler(fixo).strip() != h.hexdigest():
        p["fontes"] = ["um documento original mudou; as fontes não se editam no laço"]
    if "--fixar" in sys.argv:
        fixo.write_text(h.hexdigest() + "\n")
    ids, trechos, links = [], [], []
    cache = {}
    for rel in notas():
        f = DOCS / rel
        if not f.exists() or (prefixos and not rel.startswith(tuple(prefixos))):
            continue
        t = ler(f)
        ids += [f"{rel}: {x}" for x in sorted(set(re.findall(r"\b(?:HU\d\d|T\d\d)\b", t)) - IDS)]
        ids += [f"{rel}: #{x}" for x in sorted(set(re.findall(r"SesiLab/issues/(\d+)", t)) - ISSUES)]
        trechos += [f"{rel}: «{x[:140]}»" for x in excertos(t) if not excerto_ok(x)]
        for alvo in re.findall(r"\]\(<?([^)>\s]+)>?\)", re.sub(r"```.*?```", "", t, flags=re.S)):
            if re.match(r"\w+:", alvo):
                continue
            arq, _, anc = urllib.parse.unquote(alvo).partition("#")
            q = (f.parent / arq).resolve() if arq else f
            if not q.exists():
                links.append(f"{rel}: {alvo}")
            elif anc and q.suffix == ".md":
                if q not in cache:
                    cache[q] = ancoras(ler(q))
                if anc not in cache[q]:
                    links.append(f"{rel}: {alvo} (âncora)")
    for nome, v in (("ids", ids), ("trechos", trechos), ("links", links)):
        if v:
            p[nome] = v
    return p


def main():
    prefixos = [a for a in sys.argv[1:] if not a.startswith("--")]
    saida, soma, peso = {}, 0, 0
    for rel, (w, fn) in notas().items():
        if prefixos and not rel.startswith(tuple(prefixos)):
            continue
        f = DOCS / rel
        chk = fn(ler(f)) if f.exists() else [(1, 0, "a nota não existe")]
        nota = 100 * sum(a * max(0, min(1, b)) for a, b, _ in chk) / sum(a for a, _, _ in chk)
        saida[rel] = {"nota": round(nota, 2), "falta": [m for _, b, m in chk if b < 0.999]}
        soma, peso = soma + w * nota, peso + w
    p = portoes(prefixos)
    geral = round(soma / peso, 3)
    if "--json" in sys.argv:
        print(json.dumps({"score": geral, "portoes": p, "notas": saida}, ensure_ascii=False))
        return
    print(f"score {geral}   portões: {'ok' if not p else 'REPROVADO'}")
    for k, v in p.items():
        print(f"  [{k}] " + "\n         ".join(v[:12]))
    for rel, r in sorted(saida.items(), key=lambda x: x[1]["nota"]):
        print(f"{r['nota']:6.1f}  {rel}")
        if prefixos:
            for m in r["falta"]:
                print(f"          - {m}")
    sys.exit(1 if p else 0)


if __name__ == "__main__":
    main()
