#!/usr/bin/env python3
"""Gera as páginas da Imersão Do chat ao agente (PT na raiz, EN em en/, ES em es/).

Fonte única do conteúdo: conteudo/paginas.py. Traduções: i18n/<lang>.json (texto PT → texto traduzido).
Uso:
  python3 scripts/build.py            # gera PT, EN e ES
  python3 scripts/build.py --textos   # escreve i18n/_textos.json (todos os textos traduzíveis do PT)
"""
import html, json, re, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "conteudo"))
import paginas as C  # noqa: E402
import dia2  # noqa: E402

C.TURNOS["dia2"] = dia2.TURNO
C.PAGINAS += dia2.PAGINAS
ORDEM = ("manha", "tarde", "dia2")  # seções, na ordem do menu

REPO = "imersao-chat-agentes"
GITHUB = f"https://github.com/inematds/{REPO}"
SITE = f"https://inematds.github.io/{REPO}/"

UI = {
    "pt": dict(lang="pt-BR", idioma="Idioma", manha="Manhã", tarde="Tarde", dia2="Dia 2", inicio="Início",
               temaClaro="Tema claro", temaEscuro="Tema escuro", copiar="Copiar", copiado="Copiado",
               selecione="Selecione e copie", apresentar="Apresentar", ant="← Anterior", prox="Próximo →",
               sair="Sair (Esc)", pronto="Pronto quando", aprofunde="Para ir além", anterior="Anterior",
               proximo="Próximo", abrir="Abrir", rodape="Imersão Do chat ao agente · INEMA.CLUB",
               dica_apresentar="Dica: o botão Apresentar mostra um slide por tela; use as setas do teclado.",
               topicos="Os tópicos", dia="Dia 1", saiba="Ver os tópicos", onde="📁 Onde fica:",
               so_dif="⚠️ No Windows o comando muda: abra a aba Windows (PowerShell). Dentro da VPS ou do WSL, use a aba Mac / Linux.",
               so_igual="✓ Igual no Mac, no Linux e no Windows.",
               so_cada="⚠️ Cada sistema tem o seu comando: abra a aba do seu (Windows, Mac ou VPS).",
               so_linux="🐧 Roda dentro do Linux (VPS ou WSL): o mesmo comando para quem veio do Mac ou do Windows."),
    "en": dict(lang="en", idioma="Language", manha="Morning", tarde="Afternoon", dia2="Day 2", inicio="Home",
               temaClaro="Light theme", temaEscuro="Dark theme", copiar="Copy", copiado="Copied",
               selecione="Select and copy", apresentar="Present", ant="← Previous", prox="Next →",
               sair="Exit (Esc)", pronto="Done when", aprofunde="Go further", anterior="Previous",
               proximo="Next", abrir="Open", rodape="Immersion From chat to agent · INEMA.CLUB",
               dica_apresentar="Tip: the Present button shows one slide per screen; use the arrow keys.",
               topicos="The topics", dia="Day 1", saiba="See the topics", onde="📁 Where it is:",
               so_dif="⚠️ On Windows the command is different: open the Windows (PowerShell) tab. Inside the VPS or WSL, use the Mac / Linux tab.",
               so_igual="✓ Same on Mac, Linux and Windows.",
               so_cada="⚠️ Each system has its own command: open your tab (Windows, Mac or VPS).",
               so_linux="🐧 Runs inside Linux (VPS or WSL): the same command whether you came from Mac or Windows."),
    "es": dict(lang="es", idioma="Idioma", manha="Mañana", tarde="Tarde", dia2="Dia 2", inicio="Inicio",
               temaClaro="Tema claro", temaEscuro="Tema oscuro", copiar="Copiar", copiado="Copiado",
               selecione="Selecciona y copia", apresentar="Presentar", ant="← Anterior", prox="Siguiente →",
               sair="Salir (Esc)", pronto="Listo cuando", aprofunde="Para ir más allá", anterior="Anterior",
               proximo="Siguiente", abrir="Abrir", rodape="Inmersión Del chat al agente · INEMA.CLUB",
               dica_apresentar="Consejo: el botón Presentar muestra una diapositiva por pantalla; usa las flechas del teclado.",
               topicos="Los temas", dia="Día 1", saiba="Ver los temas", onde="📁 Dónde está:",
               so_dif="⚠️ En Windows el comando cambia: abre la pestaña Windows (PowerShell). Dentro de la VPS o de WSL, usa la pestaña Mac / Linux.",
               so_igual="✓ Igual en Mac, Linux y Windows.",
               so_cada="⚠️ Cada sistema tiene su comando: abre la pestaña del tuyo (Windows, Mac o VPS).",
               so_linux="🐧 Corre dentro de Linux (VPS o WSL): el mismo comando vengas de Mac o de Windows."),
}
LANGS = ["pt", "en", "es"]

# ---------------------------------------------------------------- tradução
TR = {}
FALTA = set()


def carrega(lang):
    global TR
    TR = {}
    if lang != "pt":
        arq = RAIZ / "i18n" / f"{lang}.json"
        if arq.exists():
            TR = json.loads(arq.read_text(encoding="utf-8"))


def t(s):
    """Texto traduzido (PT passa direto)."""
    if not s or not TR and LANG_ATUAL == "pt":
        return s
    if LANG_ATUAL == "pt":
        return s
    if s in TR:
        return TR[s]
    FALTA.add(s)
    return s


LANG_ATUAL = "pt"
COLETA = []


def coleta(s):
    if s and s not in COLETA:
        COLETA.append(s)


def inline(s):
    """**negrito** e `código` → HTML (o resto é escapado)."""
    s = html.escape(t(s), quote=False)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", s)
    return s


# ---------------------------------------------------------------- visuais
def vis(v):
    if not v:
        return ""
    tipo, dados = v[0], v[1]
    if tipo == "fluxo":
        partes = []
        for k, (ico, tit, sub) in enumerate(dados):
            if k:
                partes.append('<span class="seta" aria-hidden="true">→</span>')
            partes.append(f'<div class="caixa"><div class="i" aria-hidden="true">{ico}</div><b>{inline(tit)}</b>'
                          + (f"<span>{inline(sub)}</span>" if sub else "") + "</div>")
        return f'<div class="fluxo">{"".join(partes)}</div>'
    if tipo == "arvore":
        linhas = []
        for ind, nome, com, pasta in dados:
            pre = "    " * ind
            m = re.match(r"^(.*?\()(.+)(\).*)$", nome)
            n = html.escape(m.group(1) + t(m.group(2)) + m.group(3)) if m else html.escape(nome)
            n = f'<span class="d">{n}</span>' if pasta else n
            c = f'  <span class="k"># {inline(com)}</span>' if com else ""
            linhas.append(pre + n + c)
        return f'<div class="arvore" role="img" aria-label="{html.escape(t(v[2]) if len(v) > 2 else "")}">' + "\n".join(linhas) + "</div>"
    if tipo == "colunas":
        cols = []
        for ico, tit, itens, *tag in dados:
            tg = f' <span class="tag">{inline(tag[0])}</span>' if tag and tag[0] else ""
            lis = "".join(f"<li>{inline(i)}</li>" for i in itens)
            cols.append(f'<div class="coluna"><h4><span aria-hidden="true">{ico}</span>{inline(tit)}{tg}</h4><ul>{lis}</ul></div>')
        return f'<div class="colunas">{"".join(cols)}</div>'
    if tipo == "chave":
        pub, priv = dados
        def lado(d, cls):
            ico, tit, cod, txt = d
            return (f'<div class="lado {cls}"><div class="i" aria-hidden="true">{ico}</div><b>{inline(tit)}</b>'
                    f'<code>{html.escape(cod)}</code><span>{inline(txt)}</span></div>')
        return f'<div class="chave">{lado(priv, "priv")}<div class="meio" aria-hidden="true">⇄</div>{lado(pub, "pub")}</div>'
    if tipo == "links":
        return '<div class="links">' + "".join(
            f'<a href="{html.escape(u)}" target="_blank" rel="noopener"><span class="i" aria-hidden="true">{ico}</span>'
            f'<b>{inline(tit)}</b><span>{inline(d)}</span></a>' for ico, tit, d, u in dados) + "</div>"
    if tipo == "raias":
        return raias(*v[1:])
    if tipo == "tabela":
        cab, linhas = dados
        th = "".join(f"<th>{inline(c)}</th>" for c in cab)
        trs = "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in l) + "</tr>" for l in linhas)
        return f'<div class="tabela-cx"><table class="tabela"><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>'
    raise ValueError(tipo)


def raias(cols, nomes, passos, liga):
    """Diagrama em raias: uma linha por fila, uma caixa por fase. A linha amarela (SVG) passa por trás das caixas."""
    n = len(nomes)
    linhas = "".join(f'<div class="faixa" style="grid-row:{k + 1}"></div><div class="raia" style="grid-row:{k + 1}"><b>{inline(a)}</b>'
                     + (f"<span>{inline(b)}</span>" if b else "") + "</div>" for k, (a, b) in enumerate(nomes))
    svg = ""
    if liga:
        d = []
        for (r1, c1, l1, *_), (r2, c2, l2, *_) in zip(passos, passos[1:]):
            d.append(f"M{c1 + l1 / 2} {r1 + .5}H{c2}V{r2 + .5}H{c2 + l2 / 2}")
        svg = (f'<svg class="linhas" style="grid-row:1/{n + 1};grid-column:2/{cols + 2}" viewBox="0 0 {cols} {n}" '
               f'preserveAspectRatio="none" aria-hidden="true"><path d="{"".join(d)}"/></svg>')
    caixas = "".join(
        f'<div class="fase{" " + tp if tp else ""}" style="grid-row:{r + 1};grid-column:{c + 2}/span {l}">'
        + (f'<i aria-hidden="true">{k}</i>' if liga else "") + f'<b>{inline(tit)}</b>' + (f"<span>{inline(sub)}</span>" if sub else "") + "</div>"
        for k, (r, c, l, tit, sub, tp) in enumerate(passos, 1))
    return (f'<div class="raias-cx" tabindex="0"><div class="raias" style="--c:{cols};--r:{n}">{linhas}{svg}{caixas}</div></div>')


def coleta_vis(v):
    if not v:
        return
    tipo, dados = v[0], v[1]
    if tipo == "fluxo":
        for _, a, b in dados:
            coleta(a); coleta(b)
    elif tipo == "arvore":
        for _i, nome, com, _p in dados:
            coleta(com)
            m = re.match(r"^(.*?\()(.+)(\).*)$", nome)
            if m:
                coleta(m.group(2))
        if len(v) > 2:
            coleta(v[2])
    elif tipo == "colunas":
        for _, tit, itens, *tag in dados:
            coleta(tit); [coleta(i) for i in itens]
            if tag:
                coleta(tag[0])
    elif tipo == "chave":
        for d in dados:
            coleta(d[1]); coleta(d[3])
    elif tipo == "links":
        for _, tit, d, _u in dados:
            coleta(tit); coleta(d)
    elif tipo == "raias":
        for a, b in v[2]:
            coleta(a); coleta(b)
        for _r, _c, _l, tit, sub, _t in v[3]:
            coleta(tit); coleta(sub)
    elif tipo == "tabela":
        cab, linhas = dados
        [coleta(c) for c in cab]
        [coleta(c) for l in linhas for c in l]


# ---------------------------------------------------------------- terminal
NOTA_CHAT = "Mande **uma linha por mensagem**: o **Copiar** copia uma de cada vez."
NOTA_LINHA = "Este bloco abre um programa ou faz perguntas no meio: o **Copiar** copia uma linha por vez. Cole, rode, responda (ou saia do programa) e clique de novo."


# comando que abre um programa ou faz pergunta: o Copiar passa a copiar uma linha por vez
INTERATIVO = re.compile(r"^(sudo |nano |ssh-keygen|ssh -T|ssh [a-z@0-9.]+$|adduser|gh auth login|claude$|codex$|codex login|tmux |"
                        r"Set-ExecutionPolicy|winget |wsl --install|rmdir /s|.*\| ?(sudo -E )?(ba)?sh( -)?$|.*\| ?iex$|"
                        r"docker run .*-it|docker compose exec|python3? -m intelecto (configurar|telegram|conversar|cofre))")


def interativo(cmd):
    return sum(1 for _, ls in cmd["abas"] for ln in _comandos(ls) if INTERATIVO.match(ln)) > 0 and \
        any(len(_comandos(ls)) > 1 for _, ls in cmd["abas"])


def tipo_aba(rot):
    """win | cmd | unix | arq — decide o prompt da aba."""
    low = rot.lower()
    if "powershell" in low or re.search(r"(^|·\s*)windows", low):
        return "win"
    if low.startswith("cmd"):
        return "cmd"
    if any(x in low for x in ("mac", "linux", "vps", "wsl", "ubuntu", "seu pc", "terminal", "claude code", "codex", "github")):
        return "unix"
    return "arq"


def _comandos(linhas):
    return [ln.strip() for ln in linhas if ln.strip() and not ln.startswith(("#", ">"))]


def compara_so(abas):
    """'dif' se o Windows muda, 'igual' se é o mesmo comando; None se o bloco não tem as duas abas."""
    rots = [r.lower() for r, _ in abas]
    if any("mac, linux e windows" in r or "mac, linux ou windows" in r for r in rots):
        return "igual"
    if all(any(x in r for x in ("vps", "wsl")) for r in rots):
        return "linux"
    uni = [l for r, l in abas if tipo_aba(r) == "unix" and ("mac" in r.lower())]
    win = [l for r, l in abas if tipo_aba(r) == "win"]
    if not uni or not win:
        return None
    vps = [l for r, l in abas if "vps" in r.lower()]
    # com aba VPS de comando próprio, cada sistema tem a sua aba
    if vps and _comandos(vps[0]) != _comandos(uni[0]):
        return "cada"
    if _comandos(uni[0]) != _comandos(win[0]):
        return "dif"
    return "igual"


def onde(o):
    """Linha 'Onde fica' com o caminho em cada sistema."""
    itens = " · ".join(f"<span>{inline(x)}</span>" for x in o)
    return itens


def terminal(cmd, ui, uid):
    abas = cmd["abas"]
    botoes, pres = [], []
    for k, (rot, linhas) in enumerate(abas):
        so = re.sub(r"[^a-z]", "", rot.lower())[:12] or f"s{k}"
        if len(abas) > 1:
            botoes.append(f'<button class="aba" type="button" data-so="{so}" aria-selected="{"true" if k == 0 else "false"}">{html.escape(t(rot))}</button>')
        out = []
        tipo = tipo_aba(rot)
        padrao = {"win": "PS&gt; ", "cmd": "&gt; ", "unix": "$ "}.get(tipo, "")  # arquivo, Telegram, texto: sem prompt
        for ln in linhas:
            if ln.startswith("#") and padrao:
                out.append(f'<span class="c"># {html.escape(t(ln[1:].strip()))}</span>')
            elif ln.startswith("# ") and not padrao:
                out.append(f'<span class="c"># {html.escape(t(ln[2:].strip()))}</span>')
            elif ln.startswith(">>"):
                out.append(f'<span class="o">{html.escape(t(ln[2:].strip()))}</span>')
            elif ln.startswith(">"):
                out.append(f'<span class="o">{html.escape(ln[1:].strip())}</span>')
            elif ln == "":
                out.append("")
            elif ln.startswith("$ "):
                out.append(f'<span class="p">$ </span><span class="cmd">{html.escape(ln[2:])}</span>')
            elif ln.startswith("› "):
                out.append(f'<span class="p">› </span><span class="cmd">{html.escape(ln[2:])}</span>')
            else:
                pr = f'<span class="p">{padrao}</span>' if padrao else ""
                cls = "cmd" if padrao else "cmd arq"
                out.append(f'{pr}<span class="{cls}">{html.escape(ln)}</span>')
        hid = "" if k == 0 else " hidden"
        pres.append(f'<pre data-so="{so}"{hid}>' + "\n".join(out) + "</pre>")
    rotulo_unico = "" if len(abas) > 1 else f'<span class="abas"><span class="aba" aria-selected="true">{html.escape(t(abas[0][0]))}</span></span>'
    barra = ('<div class="barra"><span class="bol"></span><span class="bol"></span><span class="bol"></span>'
             + (f'<span class="abas" role="tablist">{"".join(botoes)}</span>' if botoes else rotulo_unico)
             + f'<button class="copia" type="button">{ui["copiar"]}</button></div>')
    marca = ""
    so = compara_so(abas)
    if so:
        marca = f'<div class="so so-{so}">{ui["so_" + so]}</div>'
    if interativo(cmd):
        cmd = dict(cmd, linha=True)
    notas = ([cmd["nota"]] if cmd.get("nota") else []) + ([nota_linha(cmd)] if cmd.get("linha") else [])
    nota = "".join(f'<div class="rodape">{inline(n)}</div>' for n in notas)
    lin = ' data-linha="1"' if cmd.get("linha") else ""
    return f'<div class="term"{lin}>{barra}{marca}{"".join(pres)}{nota}</div>'


def nota_linha(cmd):
    return NOTA_CHAT if cmd["abas"][0][0] in ("Telegram", "Claude Code / Codex") else NOTA_LINHA


def coleta_cmd(cmd):
    for rot, linhas in cmd["abas"]:
        coleta(rot)
        for ln in linhas:
            if ln.startswith("#"):
                coleta(ln[1:].strip())
            elif ln.startswith(">>"):
                coleta(ln[2:].strip())
    coleta(cmd.get("nota"))
    if cmd.get("linha"):
        coleta(nota_linha(cmd))


# ---------------------------------------------------------------- moldura
def url_pagina(pid, lang):
    base = "" if lang == "pt" else f"{lang}/"
    return base + (pid + "/" if pid else "")


def rel(de_pid, de_lang, para_pid, para_lang):
    prof = (0 if de_lang == "pt" else 1) + (len(de_pid.split("/")) if de_pid else 0)
    return ("../" * prof + url_pagina(para_pid, para_lang)) or "./"


BACKLINK = ('<!-- inema-backlink:v1 -->\n<p style="display:block;width:100%;text-align:center;font-size:.85rem;margin:.75rem 0 0;opacity:.85">'
            '<a href="https://www.inema.club/cursos/398-do-chat-ao-agente-dia-1-terminal-ssh-git-e-o-seu-jarvis-em-slides-com-os-comandos/" style="color:inherit;text-decoration:underline">Ficha completa deste curso no INEMA.CLUB</a> · '
            '<a href="https://www.inema.club/aprender-inteligencia-artificial/" style="color:inherit;text-decoration:underline">Guia: como aprender inteligência artificial</a></p>\n<!-- /inema-backlink:v1 -->\n')


def moldura(pid, lang, titulo, descricao, corpo, ui, slides=False):
    prof = (0 if lang == "pt" else 1) + (len(pid.split("/")) if pid else 0)
    raiz = "../" * prof or "./"
    langs = "".join(
        f'<a{" class=\"on\" aria-current=\"true\"" if l == lang else ""} href="{rel(pid, lang, pid, l)}">{l.upper()}</a>'
        for l in LANGS)
    alt = "".join(f'<link rel="alternate" hreflang="{UI[l]["lang"]}" href="{SITE}{url_pagina(pid, l)}">' for l in LANGS)
    turno = pid.split("/")[0] if pid else ""
    menu = (f'<a href="{rel(pid, lang, "", lang)}">{ui["inicio"]}</a>'
            + "".join(f'<a{" class=on" if turno == x else ""} href="{rel(pid, lang, x, lang)}">{ui[x]}</a>' for x in ORDEM))
    controle = (f'<div class="controle" role="group" aria-label="{ui["apresentar"]}"><button type="button" data-ant>{ui["ant"]}</button>'
                f'<span></span><button type="button" data-prox>{ui["prox"]}</button>'
                f'<button type="button" data-sair>{ui["sair"]}</button></div>') if slides else ""
    txt = json.dumps({k: ui[k] for k in ("temaClaro", "temaEscuro", "copiado", "selecione")}, ensure_ascii=False)
    return f"""<!DOCTYPE html>
<html lang="{ui['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(titulo)}</title>
<meta name="description" content="{html.escape(descricao)}">
{alt}
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>🧭</text></svg>">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=JetBrains+Mono:wght@500;700&family=Sora:wght@600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{raiz}assets/site.css">
</head>
<body>
<div class="topo"><div class="wrap">
  <span class="marca">
    <a class="logo" href="{rel(pid, lang, "", lang)}">🧭 {html.escape(t(C.MARCA))}</a>
    <span class="sep" aria-hidden="true">|</span>
    <a class="inema" href="https://inema.club" target="_blank" rel="noopener">INEMA.CLUB</a>
    <span class="sep" aria-hidden="true">-</span>
    <a class="pro" href="https://inema.pro" target="_blank" rel="noopener">PRO</a>
  </span>
  <nav class="menu" aria-label="Menu">{menu}</nav>
  <span class="lang" aria-label="{ui['idioma']}">{langs}</span>
</div></div>
{corpo}
{controle}
<footer><div class="wrap">
  <nav aria-label="Rodapé">
    <span>{ui['rodape']}</span>
    <a class="inema" href="https://inema.club" target="_blank" rel="noopener">INEMA.CLUB</a>
    <a href="{GITHUB}" target="_blank" rel="noopener">GitHub</a>
  </nav>
  <button class="tema" id="tema" type="button">{ui['temaClaro']}</button>
{BACKLINK if (lang == "pt" and not pid) else ""}</div></footer>
<script>window.TXT={txt};</script>
<script src="{raiz}assets/site.js"></script>
</body>
</html>
"""


def hero(trilha_html, nm, esp, manchete, lead, fatos, visual, botoes, img=""):
    linhas = []
    for k, l in enumerate(manchete):
        linhas.append(f'<span class="l">{"<em>" + inline(l) + "</em>" if k == len(manchete) - 1 else inline(l)}</span>')
    fts = "".join(f"<li>{inline(f)}</li>" for f in fatos)
    return f"""<header class="hero" id="top"><div class="wrap">
  <div>
    <p class="trilha">{trilha_html}</p>
    <div class="marcao"><span class="nm">{inline(nm)}</span><span class="esp">{inline(esp)}</span></div>
    <h1 class="manchete">{"".join(linhas)}</h1>
    <p class="lead">{inline(lead)}</p>
    <div class="cta">{botoes}</div>
    <ul class="fatos">{fts}</ul>
  </div>
  <div class="hero-vis">{img}{vis(visual)}</div>
</div></header>"""


# ---------------------------------------------------------------- páginas
def pagina_topico(p, lista, lang, ui):
    pid = p["id"]
    turno = p["turno"]
    nome_turno = ui[turno]
    trilha = (f'<a href="{rel(pid, lang, "", lang)}">{ui["inicio"] if turno == "dia2" else ui["dia"]}</a> · <a href="{rel(pid, lang, turno, lang)}">{nome_turno}</a>'
              f' · {inline(p["rotulo"])}')
    botoes = (f'<a class="btn" href="#s1">{inline(p["botao"])}</a>'
              f'<button class="btn ghost" type="button" data-apresentar>▶ {ui["apresentar"]}</button>')
    corpo = [hero(trilha, p["nm"], p["esp"], p["manchete"], p["lead"], p["fatos"], p.get("visual"), botoes)]
    sl = []
    for k, s in enumerate(p["slides"], 1):
        txts = "".join(f'<p class="txt">{inline(x)}</p>' for x in s.get("txt", []))
        pts = ("<ul class=\"pontos\">" + "".join(f"<li>{inline(x)}</li>" for x in s["pontos"]) + "</ul>") if s.get("pontos") else ""
        blocos = []
        if s.get("vis"):
            blocos.append(vis(s["vis"]))
        if s.get("cmd"):
            for j, c in enumerate(s["cmd"] if isinstance(s["cmd"], list) else [s["cmd"]]):
                blocos.append(terminal(c, ui, f"{k}-{j}"))
        duas = " duas" if len(blocos) == 2 and s.get("lado") else ""
        cp = f'<div class="corpo{duas}">{"".join(blocos)}</div>' if blocos else ""
        ond = f'<p class="onde"><b>{ui["onde"]}</b> {onde(s["onde"])}</p>' if s.get("onde") else ""
        dica = f'<p class="dica"><b>{inline(s["dica"][0])}</b> {inline(s["dica"][1])}</p>' if s.get("dica") else ""
        alerta = f'<p class="alerta"><b>{inline(s["alerta"][0])}</b> {inline(s["alerta"][1])}</p>' if s.get("alerta") else ""
        sl.append(f'<article class="slide" id="s{k}"><header><span class="n">{k}</span><h3>{inline(s["t"])}</h3></header>'
                  f'{txts}{pts}{cp}{ond}{dica}{alerta}</article>')
    corpo.append(f'<main><section id="slides"><div class="wrap"><p class="kicker">{inline(p["kicker"])}</p>'
                 f'<p class="mut" style="margin-bottom:18px">{ui["dica_apresentar"]}</p>'
                 f'<div class="slides">{"".join(sl)}</div></div></section>')
    pr = "".join(f"<li>{inline(x)}</li>" for x in p["pronto"])
    ap = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{inline(l)}</a></li>' for l, u in p.get("aprofunde", []))
    extra = f'<div class="pronto"><h3>✓ {ui["pronto"]}</h3><ul>{pr}</ul></div>'
    if ap:
        extra += f'<div class="pronto" style="border-left-color:var(--fill);margin-top:16px"><h3>{ui["aprofunde"]}</h3><ul>{ap}</ul></div>'
    # vizinhos no mesmo turno
    mesmos = [x for x in lista if x["turno"] == turno]
    i = mesmos.index(p)
    viz = ""
    if i > 0:
        a = mesmos[i - 1]
        viz += f'<a href="{rel(pid, lang, a["id"], lang)}"><small>{ui["anterior"]}</small><b>{inline(a["titulo"])}</b></a>'
    else:
        viz += f'<a href="{rel(pid, lang, turno, lang)}"><small>{nome_turno}</small><b>{ui["topicos"]}</b></a>'
    if i < len(mesmos) - 1:
        b = mesmos[i + 1]
        viz += f'<a class="prox" href="{rel(pid, lang, b["id"], lang)}"><small>{ui["proximo"]}</small><b>{inline(b["titulo"])}</b></a>'
    else:
        k = ORDEM.index(turno) + 1
        outro = ORDEM[k] if k < len(ORDEM) else ""
        rot = ui[outro] if outro else ui["inicio"]
        viz += f'<a class="prox" href="{rel(pid, lang, outro, lang)}"><small>{ui["proximo"]}</small><b>{rot}</b></a>'
    corpo.append(f'<section class="extra"><div class="wrap">{extra}<div class="vizinhos" style="margin-top:26px">{viz}</div></div></section></main>')
    titulo = f'{t(p["titulo"])} · {t(C.MARCA)}'
    return moldura(pid, lang, titulo, t(p["lead"]), "\n".join(corpo), ui, slides=True)


def cartao(p, de_pid, lang, ui, grande=False):
    pil = "".join(f'<span class="pil">{inline(x)}</span>' for x in p.get("pilulas", []))
    return (f'<a class="cartao{" grande" if grande else ""}" href="{rel(de_pid, lang, p["id"], lang)}">'
            f'<span class="ico" aria-hidden="true">{p["ico"]}</span><span class="num">{inline(p["rotulo"])}</span>'
            f'<h3>{inline(p["titulo"])}</h3><p>{inline(p["resumo"])}</p>'
            + (f'<span class="pilulas">{pil}</span>' if pil else "")
            + f'<span class="vai">{ui["abrir"]} →</span></a>')


def pagina_turno(turno, lista, lang, ui):
    d = C.TURNOS[turno]
    pid = turno
    trilha = f'<a href="{rel(pid, lang, "", lang)}">{ui["inicio"] if turno == "dia2" else ui["dia"]}</a> · {ui[turno]}'
    botoes = f'<a class="btn" href="#topicos">{ui["saiba"]}</a>'
    corpo = [hero(trilha, d["nm"], d["esp"], d["manchete"], d["lead"], d["fatos"], d.get("visual"), botoes)]
    cards = "".join(cartao(p, pid, lang, ui) for p in lista if p["turno"] == turno)
    corpo.append(f'<main><section id="topicos"><div class="wrap"><p class="kicker">{ui["topicos"]}</p>'
                 f'<h2>{inline(d["h2"])}</h2><p class="sub">{inline(d["sub"])}</p><div class="grade">{cards}</div></div></section></main>')
    return moldura(pid, lang, f'{ui[turno]} · {t(C.MARCA)}', t(d["lead"]), "\n".join(corpo), ui)


def pagina_inicio(lista, lang, ui):
    d = C.INICIO
    botoes = (f'<a class="btn" href="{rel("", lang, "manha", lang)}">{ui["manha"]} →</a>'
              f'<a class="btn ghost" href="{rel("", lang, "tarde", lang)}">{ui["tarde"]} →</a>'
              f'<a class="btn ghost" href="{rel("", lang, "dia2", lang)}">{ui["dia2"]} →</a>')
    img = f'<figure class="foto"><img src="{rel("", lang, "", "pt")}assets/img/hero.jpg" alt="" width="1200" height="675"></figure>'.replace('"./assets','"assets')
    corpo = [hero(inline(d["trilha"]), d["nm"], d["esp"], d["manchete"], d["lead"], d["fatos"], d.get("visual"), botoes, img)]
    turnos = ""
    for tn in ORDEM:
        x = C.TURNOS[tn]
        n = sum(1 for p in lista if p["turno"] == tn)
        itens = "".join(f'<li>{inline(p["titulo"])}</li>' for p in lista if p["turno"] == tn)
        turnos += (f'<a class="cartao grande" href="{rel("", lang, tn, lang)}"><span class="ico" aria-hidden="true">{x["ico"]}</span>'
                   f'<span class="num">{(ui["dia"] + " · " if tn != "dia2" else "") + ui[tn]} · {n}</span><h3>{inline(x["cartao"])}</h3>'
                   f'<p>{inline(x["resumo"])}</p><ul class="pontos" style="margin-top:4px">{itens}</ul><span class="vai">{ui["abrir"]} →</span></a>')
    corpo.append(f'<main><section id="turnos"><div class="wrap"><p class="kicker">{inline(d["kicker"])}</p><h2>{inline(d["h2"])}</h2>'
                 f'<p class="sub">{inline(d["sub"])}</p><div class="grade">{turnos}</div></div></section>')
    pre = "".join(f'<li>{inline(x)}</li>' for x in d["precisa"])
    corpo.append(f'<section id="precisa"><div class="wrap"><p class="kicker">{inline(d["precisa_k"])}</p><h2>{inline(d["precisa_h2"])}</h2>'
                 f'<ul class="pontos">{pre}</ul></div></section></main>')
    return moldura("", lang, f'{t(C.MARCA)} · {t(d["nm"])}', t(d["lead"]), "\n".join(corpo), ui)


# ---------------------------------------------------------------- coleta de textos
def coleta_tudo():
    coleta(C.MARCA)
    d = C.INICIO
    for k in ("trilha", "nm", "esp", "lead", "kicker", "h2", "sub", "precisa_k", "precisa_h2"):
        coleta(d[k])
    [coleta(x) for x in d["manchete"] + d["fatos"] + d["precisa"]]
    coleta_vis(d.get("visual"))
    for x in C.TURNOS.values():
        for k in ("nm", "esp", "lead", "h2", "sub", "cartao", "resumo"):
            coleta(x[k])
        [coleta(y) for y in x["manchete"] + x["fatos"]]
        coleta_vis(x.get("visual"))
    for p in C.PAGINAS:
        for k in ("rotulo", "titulo", "resumo", "nm", "esp", "lead", "kicker", "botao"):
            coleta(p[k])
        [coleta(y) for y in p["manchete"] + p["fatos"] + p["pronto"] + p.get("pilulas", [])]
        [coleta(l) for l, _ in p.get("aprofunde", [])]
        coleta_vis(p.get("visual"))
        for s in p["slides"]:
            coleta(s["t"])
            [coleta(y) for y in s.get("txt", []) + s.get("pontos", []) + s.get("onde", [])]
            for k in ("dica", "alerta"):
                if s.get(k):
                    coleta(s[k][0]); coleta(s[k][1])
            coleta_vis(s.get("vis"))
            if s.get("cmd"):
                for c in (s["cmd"] if isinstance(s["cmd"], list) else [s["cmd"]]):
                    coleta_cmd(c)


def main():
    global LANG_ATUAL
    if "--textos" in sys.argv:
        coleta_tudo()
        (RAIZ / "i18n").mkdir(exist_ok=True)
        (RAIZ / "i18n" / "_textos.json").write_text(json.dumps(COLETA, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"{len(COLETA)} textos em i18n/_textos.json")
        return
    langs = [a.split("=", 1)[1] for a in sys.argv if a.startswith("--lang=")] or LANGS
    for lang in langs:
        LANG_ATUAL = lang
        carrega(lang)
        FALTA.clear()
        ui = UI[lang]
        base = RAIZ if lang == "pt" else RAIZ / lang
        n = 0
        def grava(pid, conteudo):
            nonlocal n
            pasta = base / pid if pid else base
            pasta.mkdir(parents=True, exist_ok=True)
            (pasta / "index.html").write_text(conteudo, encoding="utf-8")
            n += 1
        grava("", pagina_inicio(C.PAGINAS, lang, ui))
        for tn in ORDEM:
            grava(tn, pagina_turno(tn, C.PAGINAS, lang, ui))
        for p in C.PAGINAS:
            grava(p["id"], pagina_topico(p, C.PAGINAS, lang, ui))
        aviso = f" · {len(FALTA)} textos sem tradução" if FALTA else ""
        print(f"{lang}: {n} páginas{aviso}")
        if FALTA and "--estrito" in sys.argv:
            for s in sorted(FALTA)[:20]:
                print("   falta:", s[:90])
            sys.exit(1)


if __name__ == "__main__":
    main()
