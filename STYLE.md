# STYLE · Finance Brief / Radar financiero

Guía obligatoria para cada semana del Radar. Se basa en las semanas 40–48 de 2026 ya publicadas: úsalas como modelo de tono y extensión.

## Público y criterio
- Lectores: equipos de finanzas (CFO, controllers, fiscal, contabilidad) de grupos de retail, moda y belleza, sobre todo en España y la UE.
- Cada semana, **3 noticias reales publicadas dentro de la semana ISO** (lunes a domingo) que se cubre, de **al menos 2 categorías distintas**.
- Prioridad: España/UE primero (IVA, factura electrónica, Veri*factu, AEAT/BOE, ICAC, NIIF/IASB, ESMA, EFRAG/CSRD, aduanas, Ley de IA) y resultados de empresas del sector con impacto financiero.
- No repetir temas de `covered.txt` salvo que haya un paso nuevo de verdad (publicación en el BOE, aprobación definitiva, fecha nueva...).
- Fuentes primarias u oficiales siempre que existan (BOE, AEAT, Comisión Europea, Consejo de la UE, IFRS Foundation, ESMA, EFRAG, notas de prensa o informes de la propia empresa). Para resultados de empresas vale prensa sectorial solvente (p. ej. FashionUnited) si la cifra se contrasta.
- Nunca inventar hechos, cifras, fechas ni URL. Toda URL citada se ha abierto y respalda lo que se dice.

## Archivo semanal: `weeks/AAAA-wNN.json`
```json
{
 "w": "49 · 2026",
 "d_en": "6 December 2026",
 "d_es": "6 de diciembre de 2026",
 "en": [ {item}, {item}, {item} ],
 "es": [ {item}, {item}, {item} ],
 "evidence": [ {"id": "...", "url": "https://...", "fact": "...", "checked": "AAAA-MM-DD"}, x3 ]
}
```
- `w`: número de semana ISO sin cero a la izquierda, " · " y año.
- `d_en` / `d_es`: el **domingo** que cierra la semana.
- `en` y `es`: las mismas 3 noticias, en el mismo orden y con los mismos `id` y `cat`.
- `evidence`: una entrada por noticia, con la URL comprobada, el dato clave tal como aparece en la fuente (fecha de publicación incluida) y el día de la comprobación.

## Campos de cada noticia
| Campo | Contenido | Extensión orientativa |
|---|---|---|
| `id` | `wNN-tema-corto` en minúsculas con guiones (p. ej. `w48-es-rdl43-sif`) | único en todo el repositorio |
| `cat` | `rep` (información financiera, NIIF, auditoría, cuentas anuales) · `reg` (fiscalidad y regulación) · `esg` (sostenibilidad, CSRD/ESRS) · `retail` (resultados y estrategia de empresas del sector) · `tech` (sistemas, ERP, factura electrónica como proyecto, IA, pagos) | — |
| `t` | Titular informativo con el dato clave | 60–92 caracteres (máx. 100) |
| `what` | Qué ha pasado: quién, qué, cuándo (con fechas exactas), cifras | 500–1.000 caracteres |
| `who` | A quién afecta, concreto para retail, moda y belleza | 110–200 caracteres |
| `chg` | Qué cambia para un equipo de finanzas y por qué importa | 230–510 caracteres |
| `act` | 2–3 acciones en imperativo, breves y accionables | lista de textos |
| `s` | `["Medio · Título de la fuente", "https://..."]` | misma URL en en y es |

## Inglés
- Inglés británico, claro y directo. Fechas "23 November 2026". Importes "€85,000", "€2.78bn", "$2.5bn".

## Español
- Español de España natural, **no una traducción literal**; terminología de firma Big 4 en España: cuentas anuales, NIIF (NIIF 16, no "IFRS 16"), arrendamientos, cifra de negocios, pago fraccionado, retenciones, obligados tributarios, sistemas informáticos de facturación (SIF), declaración, información sobre sostenibilidad, alcance 3, margen EBITDA, deterioro, provisiones.
- Fechas "25 de noviembre de 2026". Números con coma decimal y punto de millar: "11,5%", "85.000 €", "2.780 millones", "8.000 M€", "2.500 M$".
- Los titulares en español pueden reformularse para que suenen naturales; el contenido debe coincidir con el inglés.

## Flujo semanal
1. Investigar y escribir `weeks/AAAA-wNN.json`.
2. Verificación independiente de cada noticia frente a su fuente (hechos, fechas dentro de la semana, coherencia en/es).
3. Añadir a `covered.txt` la línea `NN: titular 1 | titular 2 | titular 3` (titulares en español).
4. `python3 tools/build.py` debe imprimir `OK`.
5. Subir a `main` `weeks/AAAA-wNN.json` y `covered.txt` (y `radar.json` si se puede). La GitHub Action `Build radar.json` vuelve a validar y regenera `radar.json` en cada push.
