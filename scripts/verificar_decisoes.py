#!/usr/bin/env python3
"""Confere se as decisões de docs/DECISOES.md continuam valendo.

  python3 scripts/verificar_decisoes.py              banco de dados e documentos
  python3 scripts/verificar_decisoes.py web.penpot   também as telas (arquivo exportado do Penpot)

Sai com código 1 se alguma decisão foi desfeita. Usa só a biblioteca padrão do Python.
"""
import json
import re
import sys
import zipfile
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / "docs"
SQL = DOCS / "2026-12-23-review-bruno" / "banco-de-dados.sql"
falhas = []


def confere(fonte, regra, ok, detalhe=""):
    print(f"{'ok   ' if ok else 'FALHA'} {fonte:9} {regra}" + (f"\n                -> {detalhe}" if detalhe and not ok else ""))
    if not ok:
        falhas.append(regra)


def coluna(sql, tabela, nome):
    corpo = re.search(rf"CREATE TABLE {tabela} \((.*?)\n\);", sql, re.S)
    achada = re.search(rf"^\s*{nome} (.*?),?$", corpo[1], re.M) if corpo else None
    return achada[1] if achada else None


def banco():
    sql = SQL.read_text(encoding="utf-8")
    obrigatoria = lambda t, c: "NOT NULL" in (coluna(sql, t, c) or "")
    existe = lambda t, c: coluna(sql, t, c) is not None
    confere("#17", "banco: item não tem o tipo CAIXA_OFICINA", "CAIXA_OFICINA" not in sql)
    confere("#22", "banco: item tem etiqueta", existe("item", "etiqueta"))
    confere("#21", "banco: categoria de item não tem estoque mínimo", not existe("categoria_item", "estoque_minimo"))
    confere("#1 P6", "banco: toda movimentação tem usuário", obrigatoria("movimentacao", "usuario_id"))
    confere("#1 P6", "banco: todo evento de auditoria tem usuário", obrigatoria("evento_auditoria", "usuario_id"))
    confere("HU08", "banco: sigla da unidade é opcional", existe("unidade", "sigla") and not obrigatoria("unidade", "sigla"))
    confere("HU12", "banco: nº de patrimônio é opcional", existe("bem_patrimonial", "numero_patrimonio") and not obrigatoria("bem_patrimonial", "numero_patrimonio"))
    confere("#15", "banco: categoria e ícone do local aceitam vazio (em aberto)", not obrigatoria("local", "categoria_local_id") and not obrigatoria("local", "icone_id"))
    confere("HU21", "banco: ambiente do agendamento não é comparado com o da oficina (em aberto)", not re.search(r"ambiente_id\s*<>\s*\(SELECT ambiente_id FROM oficina", sql))
    confere("#12", "banco: contato da turma é texto livre", existe("turma", "contato") and not existe("turma", "email_contato"))


def documentos():
    historias = (DOCS / "HISTORIA-DE-USUARIO.md").read_text(encoding="utf-8")
    confere("geral", "documentos: as histórias avisam que há decisões mais novas", "DECISOES.md" in historias[:1500])
    hu13 = historias.split("## HU13", 1)[1].split("\n## HU14", 1)[0]
    confere("#17", "documentos: a HU13 está marcada como substituída", "#17" in hu13[:600])


def texto(no):
    return no["text"] if "text" in no else "".join(texto(c) for c in no.get("children") or [])


def ler_telas(caminho):
    """{nome da tela: [(nome da camada, texto)]}, sem camadas ocultas, telas arquivadas e notas"""
    paginas = []
    if zipfile.is_zipfile(caminho):
        with zipfile.ZipFile(caminho) as z:
            grupos = {}
            for n in z.namelist():
                m = re.fullmatch(r"files/([^/]+)/pages/([^/]+)/([^/]+)\.json", n)
                if m:
                    o = json.loads(z.read(n))
                    grupos.setdefault((m[1], m[2]), {})[o.get("id", m[3])] = o
            paginas = list(grupos.values())
    else:
        dados = json.loads(Path(caminho).read_text(encoding="utf-8"))
        paginas = [p["objects"] for p in dados["data"]["pagesIndex"].values()]
    telas = {}
    raiz = "00000000-0000-0000-0000-000000000000"
    for objs in paginas:
        for i, o in objs.items():
            cadeia, k, oculto = [], i, False
            while k in objs and k != raiz:
                cadeia.append(objs[k])
                oculto = oculto or bool(objs[k].get("hidden"))
                pai = objs[k].get("parentId")
                if pai == k:
                    break
                k = pai
            if not cadeia or oculto:
                continue
            tela = cadeia[-1]["name"]
            if cadeia[-1].get("type") != "frame" or tela.startswith(("[Substituído]", "Notas", "Seção")) or "Notas" in tela:
                continue
            conteudo = o.get("content")
            telas.setdefault(tela, []).append((o["name"], texto(conteudo).strip() if o.get("type") == "text" and isinstance(conteudo, dict) else ""))
    return telas


def penpot(caminho):
    telas = ler_telas(caminho)
    if len(telas) < 50:
        sys.exit(f"Só {len(telas)} telas em {caminho}. Exporte o arquivo web inteiro.")
    print(f"\n{len(telas)} telas e janelas em {caminho}")

    def proibido(fonte, regra, padrao, onde="", camada=False):
        achados = sorted({t for t, l in telas.items() if re.search(onde, t) for n, x in l if re.search(padrao, n if camada else x)})
        confere(fonte, "telas: " + regra, not achados, f"{len(achados)} telas, por exemplo {achados[:3]}")

    def exigido(fonte, regra, onde, padroes):
        alvo = {t: l for t, l in telas.items() if re.search(onde, t)}
        faltam = sorted({f"{t}: {p}" for t, l in alvo.items() for p in padroes if not any(re.search(p, x) for _, x in l)})
        confere(fonte, "telas: " + regra, bool(alvo) and not faltam, f"faltam {faltam[:3]}" if alvo else "a tela não existe")

    achadas = sorted(t for t in telas if re.search(r"^Caixas de oficina|caixa de oficina", t, re.I))
    confere("#17", "telas: não existe tela de Caixas de oficina", not achadas, str(achadas[:3]))
    proibido("#17", "nenhum texto cita Caixas de oficina", r"(?i)caixas? de oficina")
    proibido("#17", "o menu não tem Caixas de oficina", r"^Item · Caixas de oficina$", camada=True)
    exigido("#17", "Caixa está em Tipos de local", r"^T61 .*Tipos de local · (Desktop|Mobile)$", [r"^Caixa$"])
    proibido("#18", "o menu não tem Patrimônio", r"^Item · Patrimônio$", camada=True)
    proibido("#18", "patrimônio não tem formulário próprio de entrada ou transferência", r"^(Entrada|Transferência) de patrimônio$")
    exigido("#20", "Importar CSV está no catálogo e na transferência", r"^(T20 · Catálogo de itens|T31 · Transferência entre locais · Formulário.*) · (Desktop|Mobile)$", [r"Importar CSV"])
    proibido("#21", "Categorias de item não mostra estoque mínimo", r"(?i)m[ií]nimo", r"^T61 .*Categorias de item")
    exigido("#22", "Novo item tem todos os campos da issue", r"^HU1[12] · T21 · Novo item · (Consumível|Patrimônio)", [r"^Nome do item", r"^Tipo do item", r"^Unidade", r"^Descrição", r"^Foto", r"^Local", r"^Etiqueta", r"^Último inventário", r"^Cód\. Protheus"])
    exigido("#22", "Novo item consumível aceita validade Indefinida", r"^HU11 · T21 · Novo item · Consumível", [r"^Validade", r"^Indefinida"])
    exigido("#1 §8", "o Controlador tem a tela de pendências da importação", r"^T62 .*3 Pendências · Controlador", [r"Controlador de estoque"])
    proibido("HU08", "sigla não é obrigatória", r"^Sigla \*")
    proibido("HU12", "nº de patrimônio não é obrigatório", r"^Nº de patrimônio.*\*")
    proibido("#15", "categoria e ícone do local sem asterisco (em aberto)", r"^(Categoria|Ícone) \*", r"^HU09 · T23")


if __name__ == "__main__":
    banco()
    documentos()
    if len(sys.argv) > 1:
        penpot(sys.argv[1])
    else:
        print("\nTelas não conferidas: passe o arquivo exportado do Penpot.")
    print(f"\n{len(falhas)} decisão(ões) desfeita(s). Veja docs/DECISOES.md." if falhas else "\nTodas as decisões conferidas continuam valendo.")
    sys.exit(1 if falhas else 0)
