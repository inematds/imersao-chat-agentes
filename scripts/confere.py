#!/usr/bin/env python3
"""Confere as páginas geradas: links internos, assets, idioma (sem PT nas versões en/es), segredos e placeholders.
Sai com 1 se achar problema."""
import re, sys
from pathlib import Path
from html.parser import HTMLParser

RAIZ = Path(__file__).resolve().parent.parent
PT_RESTO = re.compile(r"\b(você|não|também|então|está|são|pasta|arquivo|comando)\b", re.I)
SEGREDO = re.compile(r"(sk-[A-Za-z0-9]{20,}|\d{8,10}:[A-Za-z0-9_-]{30,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16})")


class Links(HTMLParser):
    def __init__(self):
        super().__init__(); self.refs = []; self.texto = []; self.pula = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        for k in ("href", "src"):
            if a.get(k):
                self.refs.append(a[k])
        if tag in ("pre", "code", "script", "style"):
            self.pula += 1

    def handle_endtag(self, tag):
        if tag in ("pre", "code", "script", "style") and self.pula:
            self.pula -= 1

    def handle_data(self, d):
        if not self.pula:
            self.texto.append(d)


def main():
    erros = []
    paginas = sorted(p for p in RAIZ.rglob("index.html") if ".git" not in p.parts and "node_modules" not in p.parts)
    for p in paginas:
        h = p.read_text(encoding="utf-8")
        lp = Links(); lp.feed(h)
        rel = p.relative_to(RAIZ)
        for r in lp.refs:
            if r.startswith(("http", "mailto:", "data:", "#")):
                continue
            alvo = (p.parent / r.split("#")[0]).resolve()
            if not (alvo.exists() or (alvo / "index.html").exists()):
                erros.append(f"{rel}: link quebrado {r}")
        if "{{" in h:
            erros.append(f"{rel}: placeholder {{{{…}}}}")
        if SEGREDO.search(h):
            erros.append(f"{rel}: parece segredo: {SEGREDO.search(h).group(0)[:12]}…")
        if rel.parts[0] in ("en", "es"):
            txt = " ".join(lp.texto)
            achados = sorted(set(m.group(0).lower() for m in PT_RESTO.finditer(txt)))
            # 'pasta', 'arquivo' etc. não existem em en; em es 'pasta' existe — só barra palavras com acento em es
            if rel.parts[0] == "es":
                achados = [a for a in achados if a in ("você", "não", "também", "então", "está", "são")]
                achados = [a for a in achados if a not in ("está", "también")]
            if achados:
                erros.append(f"{rel}: texto em PT? {achados[:6]}")
    print(f"{len(paginas)} páginas conferidas")
    for e in erros:
        print("ERRO", e)
    sys.exit(1 if erros else 0)


if __name__ == "__main__":
    main()
