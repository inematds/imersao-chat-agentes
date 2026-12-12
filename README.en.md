# From chat to agent Workshop · Days 1 and 2

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

Presentation materials for Day 1 of the in-person **From chat to agent** workshop (December 11–13, 2026). The morning covers
the fundamentals nobody teaches: the terminal on Mac and Windows, folders, SSH keys, VPS, WSL, Docker, Claude Code and
Codex files, Git, and the folder structure that gives AI context. The afternoon is about your own Jarvis: INTELECTO
files, Telegram and its channels, the different versions of Jarvis, commercially available assistants, and v3. Each
topic has its own presentation page with a short explanation, a simple diagram, and ready-to-copy commands for Mac,
Windows, and the VPS.

On **Day 2**, queues: why you need one, how inemaccbot works, the flows drawn queue by queue, a channel for your niche with an
approval gate, and links to the full courses. In the afternoon of Day 1 you also get `modelos/meu-assistente.md`, a ready-made file (in Portuguese) that
Claude Code or Codex reads to build your own Jarvis.

- **Open:** https://inematds.github.io/imersao-chat-agentes/en/
- **Morning:** https://inematds.github.io/imersao-chat-agentes/en/manha/
- **Afternoon:** https://inematds.github.io/imersao-chat-agentes/en/tarde/
- **Day 2:** https://inematds.github.io/imersao-chat-agentes/en/dia2/
- In English: `/en/` · in Spanish: `/es/`

Each page has a **Present** button. Slides appear one per screen. Use the arrow keys to navigate and Esc to exit.
To open a specific slide directly, use `…/en/manha/1-terminal-ssh/#apresentar-5`.

## The three views

- **Roadmap (what to understand):** these pages.
- **Kit (what runs):** the [workshop box](https://github.com/inematds/chat-agentes-docker) (everything in one Docker container) and
  [INTELECTO](https://github.com/inematds/intelecto) / [INTELECTO v2](https://github.com/inematds/intelecto-v2).
- **Playbook (from an empty folder to a working system):** the tested step-by-step instructions are in
  [`chat-agentes-docker/PASSO-A-PASSO.md`](https://github.com/inematds/chat-agentes-docker/blob/main/PASSO-A-PASSO.md).

## The process from start to finish

| # | Step | Command | Who does it |
|---|---|---|---|
| 1 | Write or update the content (PT) | edit `conteudo/paginas.py` | 🧠 session with Nei |
| 2 | Generate the PT pages | `python3 scripts/build.py --lang=pt` | ⚙️ script |
| 3 | List the text to translate | `python3 scripts/build.py --textos` | ⚙️ script |
| 4 | Translate missing text (EN/ES) using the central translator | `python3 scripts/traduz.py en es` | 🤖 `inema-traduz` (subscription) |
| 5 | Generate PT, EN, and ES and check that every string is translated | `python3 scripts/build.py --estrito` | ⚙️ script |
| 6 | Check links and text | `python3 scripts/confere.py` | ⚙️ script |
| 7 | Publish | `git add -A && git commit -m "…" && git push` | 🧠 session |

GitHub Pages publishes through GitHub Actions (`.github/workflows/pages.yml`) on every push to `main`.

## Technical setup

The generator needs Python 3.10+, and you’ll need a browser to view the pages. There are no additional dependencies.
To view the pages locally, run:

```bash
python3 scripts/build.py
python3 -m http.server 8000   # open http://localhost:8000
```

## File structure

```
conteudo/paginas.py   content for all pages (single source, PT)
conteudo/dia2.py      Day 2 content (queues and publishing)
modelos/              ready-made files to download (meu-assistente.md)
scripts/build.py      generator (PT at the root, EN in en/, ES in es/)
scripts/traduz.py     translation through inema-traduz (never via API)
scripts/confere.py    checks internal links, commands, and untranslated text
i18n/en.json, es.json translated text (PT → translation)
assets/site.css, .js  styling (shared with the INEMA guide) and presentation mode
manha/, tarde/        generated pages (do not edit by hand)
```

The example IP addresses (203.0.113.x) come from the range reserved for documentation. The pages contain no real tokens, keys, or IDs.