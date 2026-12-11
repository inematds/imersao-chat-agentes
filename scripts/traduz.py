#!/usr/bin/env python3
"""Traduz i18n/_textos.json para en/es pelo tradutor central (inema-traduz, pela assinatura; nunca API).

Uso: python3 scripts/traduz.py en es        # só traduz o que ainda falta em i18n/<lang>.json
Cada lote vai como array JSON; a resposta tem de ser um array do mesmo tamanho.
"""
import json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
TRADUZ = os.path.expanduser("~/projetos/wifi/scripts/inema-traduz")
NOMES = {"en": "inglês (EN, público global)", "es": "espanhol (ES, América Latina)"}
GLOSSARIO = {
    "en": '"Do chat ao agente" → "From chat to agent"; "Manhã" → "Morning"; "Tarde" → "Afternoon"; "Dia 1" → "Day 1"; "Pronto quando" → "Done when"',
    "es": '"Do chat ao agente" → "Del chat al agente"; "Manhã" → "Mañana"; "Tarde" → "Tarde"; "Dia 1" → "Día 1"; "Pronto quando" → "Listo cuando"',
}
LOTE = 90


def pedido(lang, itens):
    return f"""Traduza do português do Brasil para {NOMES[lang]} cada item do array JSON abaixo.
São textos de páginas didáticas para iniciantes (terminal, SSH, Git, agentes de IA, Telegram).
Regras:
- Responda SOMENTE com um array JSON de strings, do mesmo tamanho e na mesma ordem. Nada antes nem depois.
- Mantenha intacto o que estiver entre crases (`assim`), caminhos, comandos, nomes de arquivos, URLs e números.
- Mantenha as marcas **negrito** em volta do trecho traduzido equivalente.
- Não traduza nomes próprios: INEMA.CLUB, INTELECTO, Jarvis, Claude, Codex, Claude Code, GitHub, Telegram, BotFather,
  PowerShell, WSL, Docker, Termius, OpenClaw, Hermes Agent, Manus, Vercel, Conductor, v3.
- Glossário: {GLOSSARIO[lang]}.
- Tom direto, "you"/"tú" informal, frases curtas, sem acrescentar nada.

{json.dumps(itens, ensure_ascii=False, indent=0)}"""


def roda(lang, itens):
    for tentativa in range(3):
        r = subprocess.run([TRADUZ], input=pedido(lang, itens), capture_output=True, text=True, timeout=900)
        txt = r.stdout.strip()
        ini, fim = txt.find("["), txt.rfind("]")
        try:
            out = json.loads(txt[ini:fim + 1])
            if isinstance(out, list) and len(out) == len(itens) and all(isinstance(x, str) for x in out):
                return dict(zip(itens, out))
        except Exception:
            pass
        print(f"  {lang}: lote de {len(itens)} voltou inválido (tentativa {tentativa + 1})", flush=True)
    return {}


def main():
    langs = sys.argv[1:] or ["en", "es"]
    textos = json.loads((RAIZ / "i18n/_textos.json").read_text(encoding="utf-8"))
    tarefas = []
    for lang in langs:
        arq = RAIZ / f"i18n/{lang}.json"
        feito = json.loads(arq.read_text(encoding="utf-8")) if arq.exists() else {}
        falta = [t for t in textos if t not in feito]
        print(f"{lang}: {len(falta)} textos a traduzir", flush=True)
        for i in range(0, len(falta), LOTE):
            tarefas.append((lang, falta[i:i + LOTE]))
    res = {l: {} for l in langs}
    with ThreadPoolExecutor(max_workers=4) as ex:
        for (lang, _), d in zip(tarefas, ex.map(lambda t: roda(*t), tarefas)):
            res[lang].update(d)
            print(f"  {lang}: +{len(d)}", flush=True)
    for lang in langs:
        arq = RAIZ / f"i18n/{lang}.json"
        feito = json.loads(arq.read_text(encoding="utf-8")) if arq.exists() else {}
        feito.update(res[lang])
        arq.write_text(json.dumps(feito, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"{lang}: {len(feito)} no total", flush=True)


if __name__ == "__main__":
    main()
