# dintea-radar

Finance Brief / Radar financiero semanal de [dinteaconsulting.com](https://dinteaconsulting.com).

## Cómo funciona
- Cada semana se añade un archivo `weeks/AAAA-wNN.json` con 3 noticias en inglés y español y sus evidencias (formato y estilo en [STYLE.md](STYLE.md)).
- `tools/build.py` valida todas las semanas y genera `radar.json` (todas las semanas, de la más reciente a la más antigua).
- La GitHub Action **Build radar.json** (`.github/workflows/build.yml`) ejecuta `build.py` en cada push a `main` y guarda `radar.json`. La primera vez importa las semanas 40–48 de 2026 desde la web (`tools/import_site.py`).
- La web lee `https://raw.githubusercontent.com/dintea-coding/dintea-radar/main/radar.json` mediante `assets/radar.php` (caché de una hora; si GitHub falla, usa su copia local). No hay que subir nada al servidor.
- Las semanas 1–39 de 2026 están dentro de `assets/site.js` en la web, no aquí.
- `covered.txt` lista los titulares ya publicados para no repetir temas.

## Tarea semanal
La tarea programada «Radar financiero semanal (dintea)» se ejecuta los lunes: investiga la semana ISO que acaba de terminar, verifica cada noticia con un agente independiente, actualiza `covered.txt`, comprueba `build.py` y sube los cambios a `main`.
