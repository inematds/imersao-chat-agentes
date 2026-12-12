# Inmersión Del chat al agente · Días 1 y 2

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Material de presentación del Día 1 de la inmersión presencial **Del chat al agente** (del 11 al 13 de diciembre de 2026). Por la mañana se cubren los fundamentos que nadie enseña, desde la terminal en Mac y Windows, las carpetas, la clave SSH, la VPS, WSL y Docker hasta los archivos de Claude Code y Codex, Git y la estructura de carpetas que da contexto a la IA. Por la tarde, el tema es tu propio Jarvis, con los archivos de INTELECTO, Telegram y sus canales, las versiones de Jarvis, los asistentes del mercado y el v3. Cada tema tiene su propia página de presentación con una explicación breve, un esquema sencillo y los comandos para Mac, Windows y la VPS listos para copiar.

El **Día 2**, las colas: por qué usar una, cómo trabaja inemaccbot, los flujos dibujados cola por cola, el canal de tu nicho con
aprobación y los enlaces a los cursos completos. En la tarde del Día 1 también está `modelos/meu-assistente.md`, un archivo listo (en portugués) que
Claude Code o Codex lee para construir tu Jarvis.

- **Abrir** https://inematds.github.io/imersao-chat-agentes/es/
- **Mañana** https://inematds.github.io/imersao-chat-agentes/es/manha/
- **Tarde** https://inematds.github.io/imersao-chat-agentes/es/tarde/
- **Día 2:** https://inematds.github.io/imersao-chat-agentes/es/dia2/
- En inglés (`/en/`) · en español (`/es/`)

Cada página tiene el botón **Presentar**. Se muestra una diapositiva por pantalla. Usa las flechas del teclado para navegar y Esc para salir.
Para abrir directamente una diapositiva, usa `…/es/manha/1-terminal-ssh/#apresentar-5`.

## Las tres perspectivas

- **Roadmap (qué entender)** · Estas páginas.
- **Kit (qué puedes ejecutar)** · El [paquete de la inmersión](https://github.com/inematds/chat-agentes-docker) (todo en Docker) y
  [INTELECTO](https://github.com/inematds/intelecto) / [INTELECTO v2](https://github.com/inematds/intelecto-v2).
- **Playbook (de la carpeta vacía al sistema)** · Las instrucciones paso a paso ya probadas están en
  [`chat-agentes-docker/PASSO-A-PASSO.md`](https://github.com/inematds/chat-agentes-docker/blob/main/PASSO-A-PASSO.md).

## El proceso de principio a fin

| # | Paso | Comando | Quién lo hace |
|---|---|---|---|
| 1 | Escribir o modificar el contenido (PT) | editar `conteudo/paginas.py` | 🧠 sesión con Nei |
| 2 | Generar las páginas en PT | `python3 scripts/build.py --lang=pt` | ⚙️ script |
| 3 | Enumerar los textos traducibles | `python3 scripts/build.py --textos` | ⚙️ script |
| 4 | Traducir lo que falta (EN/ES) con el traductor central | `python3 scripts/traduz.py en es` | 🤖 `inema-traduz` (suscripción) |
| 5 | Generar las versiones en PT, EN y ES y comprobar que todo esté traducido | `python3 scripts/build.py --estrito` | ⚙️ script |
| 6 | Comprobar los enlaces y los textos | `python3 scripts/confere.py` | ⚙️ script |
| 7 | Publicar | `git add -A && git commit -m "…" && git push` | 🧠 sesión |

GitHub Pages publica el sitio mediante GitHub Actions (`.github/workflows/pages.yml`) con cada push a `main`.

## Instalación técnica

El generador solo requiere Python 3.10+ y las páginas se pueden ver en un navegador. Para verlas en local, ejecuta estos comandos.

```bash
python3 scripts/build.py
python3 -m http.server 8000   # abre http://localhost:8000
```

La estructura del proyecto es la siguiente.

```
conteudo/paginas.py   contenido de todas las páginas (fuente única, PT)
conteudo/dia2.py      contenido del Día 2 (colas y publicaciones)
modelos/              archivos listos para descargar (meu-assistente.md)
scripts/build.py      generador (PT en la raíz, EN en en/, ES en es/)
scripts/traduz.py     traducción mediante inema-traduz (sin usar la API)
scripts/confere.py    comprueba los enlaces internos, los comandos y los textos sin traducir
i18n/en.json, es.json textos traducidos (PT → traducción)
assets/site.css, .js  diseño visual (misma base que la guía INEMA) y modo de presentación
manha/, tarde/        páginas generadas (no editar a mano)
```

Las direcciones IP de los ejemplos (203.0.113.x) pertenecen al rango reservado para documentación. En las páginas no aparece ningún token, clave ni ID real.