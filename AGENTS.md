# Imersão Do chat ao agente — páginas de apresentação

- Conta e autoria: inematds <inematds@gmail.com> (author e committer).
- Conteúdo: `conteudo/paginas.py` (fonte única, PT). Gerador: `scripts/build.py`. Não edite o HTML gerado.
- Tradução: `python3 scripts/build.py --textos` e depois `python3 scripts/traduz.py en es` (tradutor central `inema-traduz`, pela assinatura; nunca API).
- Antes de publicar: `python3 scripts/build.py --estrito` e `python3 scripts/confere.py` saindo 0.
- Comandos nas páginas: só os testados (caixa da imersão `chat-agentes-docker/PASSO-A-PASSO.md`, READMEs do INTELECTO) ou da documentação oficial. IP de exemplo: 203.0.113.x. Nenhum token, chave, chat ID ou IP real.
- As páginas ficam em `manha/` e `tarde/`, fora de `guia/`: são apresentações com comandos, a pedido do Nei (11/12/2026).
- Publicação: commit + push na `main`; GitHub Pages por Actions.
- Dia 1 (`conteudo/paginas.py`) e Dia 2 (`conteudo/dia2.py`, curto: explica, desenha os fluxos em raias e aponta os cursos). O Dia 3 entra quando o Nei mandar o conteúdo.
- Os fluxos do Dia 2 vêm dos `flow.json` dos projetos e de `inemaccbot/src/fila/filas.ts`: mudou lá, confira aqui.
