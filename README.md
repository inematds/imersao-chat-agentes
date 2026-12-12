# Imersão Do chat ao agente · Dias 1 e 2

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

Material de apresentação do Dia 1 da imersão presencial **Do chat ao agente** (11 a 13/12/2026). De manhã, a base que
ninguém ensina: terminal no Mac e no Windows, pastas, chave SSH, VPS, WSL, Docker, os arquivos do Claude Code e do
Codex, Git e a estrutura de pastas que dá contexto à IA. À tarde, o seu Jarvis: os arquivos do INTELECTO, o Telegram e
seus canais, as versões do Jarvis, os assistentes do mercado, o v3 e o `modelos/meu-assistente.md`: um arquivo pronto que o
Claude Code ou o Codex lê para construir o seu Jarvis. Cada tópico é uma página de apresentação com
explicação curta, desenho simples e os comandos do Mac, do Windows e da VPS prontos para copiar.

No **Dia 2**, as filas: por que uma fila, como o inemaccbot trabalha, os fluxos desenhados fila por fila, o canal do seu
nicho com portão de aprovação e os links dos cursos completos.

- **Abrir:** https://inematds.github.io/imersao-chat-agentes/
- **Manhã:** https://inematds.github.io/imersao-chat-agentes/manha/
- **Tarde:** https://inematds.github.io/imersao-chat-agentes/tarde/
- **Dia 2:** https://inematds.github.io/imersao-chat-agentes/dia2/
- Em inglês: `/en/` · em espanhol: `/es/`

Cada página tem o botão **Apresentar**: um slide por tela, setas do teclado para navegar, Esc para sair.
Para abrir direto num slide: `…/manha/1-terminal-ssh/#apresentar-5`.

## As três visões

- **Roadmap (o que entender):** estas páginas.
- **Kit (o que roda):** a [caixa da imersão](https://github.com/inematds/chat-agentes-docker) (tudo num Docker) e o
  [INTELECTO](https://github.com/inematds/intelecto) / [INTELECTO v2](https://github.com/inematds/intelecto-v2).
- **Playbook (da pasta vazia ao sistema):** o passo a passo testado está em
  [`chat-agentes-docker/PASSO-A-PASSO.md`](https://github.com/inematds/chat-agentes-docker/blob/main/PASSO-A-PASSO.md).

## O processo, do início ao fim

| # | Passo | Comando | Quem faz |
|---|---|---|---|
| 1 | Escrever ou mudar o conteúdo (PT) | editar `conteudo/paginas.py` | 🧠 sessão com o Nei |
| 2 | Gerar as páginas PT | `python3 scripts/build.py --lang=pt` | ⚙️ script |
| 3 | Listar os textos traduzíveis | `python3 scripts/build.py --textos` | ⚙️ script |
| 4 | Traduzir o que falta (EN/ES), pelo tradutor central | `python3 scripts/traduz.py en es` | 🤖 `inema-traduz` (assinatura) |
| 5 | Gerar PT, EN e ES e conferir que nada ficou sem tradução | `python3 scripts/build.py --estrito` | ⚙️ script |
| 6 | Conferir links e textos | `python3 scripts/confere.py` | ⚙️ script |
| 7 | Publicar | `git add -A && git commit -m "…" && git push` | 🧠 sessão |

O GitHub Pages publica pelo GitHub Actions (`.github/workflows/pages.yml`) a cada push na `main`.

## Instalação técnica

Não há dependências: Python 3.10+ para o gerador e um navegador para ver. Para ver localmente:

```bash
python3 scripts/build.py
python3 -m http.server 8000   # abra http://localhost:8000
```

Estrutura:

```
modelos/               arquivos prontos para baixar (meu-assistente.md)
conteudo/paginas.py   conteúdo de todas as páginas (fonte única, PT)
conteudo/dia2.py      conteúdo do Dia 2 (filas e publicações)
scripts/build.py      gerador (PT na raiz, EN em en/, ES em es/)
scripts/traduz.py     tradução pelo inema-traduz (nunca API)
scripts/confere.py    confere links internos, comandos e textos sem tradução
i18n/en.json, es.json textos traduzidos (PT → tradução)
assets/site.css, .js  visual (mesma base do guia INEMA) e modo apresentação
manha/, tarde/        páginas geradas (não editar à mão)
```

Os IPs dos exemplos (203.0.113.x) são da faixa reservada para documentação. Nenhum token, chave ou ID real aparece nas páginas.

## Mais no INEMA.CLUB

- Ficha deste curso: https://www.inema.club/cursos/398-do-chat-ao-agente-dia-1-terminal-ssh-git-e-o-seu-jarvis-em-slides-com-os-comandos/
- Guia: como aprender inteligência artificial: https://www.inema.club/aprender-inteligencia-artificial/
- Todos os cursos: https://www.inema.club/cursos/
