#!/usr/bin/env python3
"""Valida weeks/*.json y genera radar.json para dinteaconsulting.com.

Uso:  python3 tools/build.py          (desde la raíz del repositorio)
Imprime "OK ..." si todo es correcto; si no, lista los errores y sale con código 1.
"""
import datetime
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
WEEKS = ROOT / "weeks"
OUT = ROOT / "radar.json"

CATS = {"rep", "reg", "esg", "retail", "tech"}
ITEM_KEYS = ["id", "cat", "t", "what", "who", "chg", "act", "s"]
FILE_RE = re.compile(r"^(\d{4})-w(\d{2})\.json$")
W_RE = re.compile(r"^(\d{1,2}) · (\d{4})$")
MONTHS_EN = ["January", "February", "March", "April", "May", "June", "July",
             "August", "September", "October", "November", "December"]
MONTHS_ES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio",
             "agosto", "septiembre", "octubre", "noviembre", "diciembre"]


def sunday_of(year, week):
    return datetime.date.fromisocalendar(year, week, 7)


def check_item(it, where, errors):
    if not isinstance(it, dict):
        errors.append(f"{where}: el item no es un objeto")
        return
    missing = [k for k in ITEM_KEYS if k not in it]
    extra = [k for k in it if k not in ITEM_KEYS]
    if missing:
        errors.append(f"{where}: faltan campos {missing}")
    if extra:
        errors.append(f"{where}: campos no previstos {extra}")
    for k in ("id", "t", "what", "who", "chg"):
        if k in it and (not isinstance(it[k], str) or not it[k].strip()):
            errors.append(f"{where}: '{k}' vacío o no es texto")
    if it.get("cat") not in CATS:
        errors.append(f"{where}: cat '{it.get('cat')}' no es una de {sorted(CATS)}")
    act = it.get("act")
    if not (isinstance(act, list) and 1 <= len(act) <= 4 and all(isinstance(a, str) and a.strip() for a in act)):
        errors.append(f"{where}: 'act' debe ser una lista de 1 a 4 textos")
    s = it.get("s")
    if not (isinstance(s, list) and len(s) == 2 and all(isinstance(x, str) for x in s)
            and s[1].startswith("https://")):
        errors.append(f"{where}: 's' debe ser [\"Medio · Título\", \"https://...\"]")
    if isinstance(it.get("t"), str) and len(it["t"]) > 100:
        errors.append(f"{where}: titular de {len(it['t'])} caracteres (máximo 100)")


def load_week(path, errors):
    m = FILE_RE.match(path.name)
    if not m:
        errors.append(f"{path.name}: el nombre debe ser AAAA-wNN.json")
        return None
    year, week = int(m.group(1)), int(m.group(2))
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        errors.append(f"{path.name}: JSON no válido ({e})")
        return None
    for k in ("w", "d_en", "d_es", "en", "es", "evidence"):
        if k not in data:
            errors.append(f"{path.name}: falta '{k}'")
    if any(k not in data for k in ("w", "d_en", "d_es", "en", "es")):
        return None
    wm = W_RE.match(str(data["w"]))
    if not wm or int(wm.group(1)) != week or int(wm.group(2)) != year:
        errors.append(f"{path.name}: 'w' debe ser \"{week} · {year}\" (es \"{data['w']}\")")
    sun = sunday_of(year, week)
    d_en = f"{sun.day} {MONTHS_EN[sun.month - 1]} {sun.year}"
    d_es = f"{sun.day} de {MONTHS_ES[sun.month - 1]} de {sun.year}"
    if data["d_en"] != d_en:
        errors.append(f"{path.name}: d_en debe ser \"{d_en}\" (domingo de la semana)")
    if data["d_es"] != d_es:
        errors.append(f"{path.name}: d_es debe ser \"{d_es}\" (domingo de la semana)")
    for lang in ("en", "es"):
        items = data[lang]
        if not (isinstance(items, list) and len(items) == 3):
            errors.append(f"{path.name}: '{lang}' debe tener 3 noticias")
            continue
        for i, it in enumerate(items):
            check_item(it, f"{path.name} {lang}[{i}]", errors)
    if isinstance(data["en"], list) and isinstance(data["es"], list):
        ids_en = [x.get("id") for x in data["en"] if isinstance(x, dict)]
        ids_es = [x.get("id") for x in data["es"] if isinstance(x, dict)]
        if ids_en != ids_es:
            errors.append(f"{path.name}: los id de en y es no coinciden ({ids_en} / {ids_es})")
        if len(set(ids_en)) != len(ids_en):
            errors.append(f"{path.name}: hay id repetidos")
        for x, y in zip(data["en"], data["es"]):
            if isinstance(x, dict) and isinstance(y, dict) and x.get("cat") != y.get("cat"):
                errors.append(f"{path.name}: la categoría de '{x.get('id')}' no coincide en en/es")
            if isinstance(x, dict) and isinstance(y, dict) and x.get("s", [None, None])[1:] != y.get("s", [None, None])[1:]:
                errors.append(f"{path.name}: la fuente (URL) de '{x.get('id')}' no coincide en en/es")
        ev = data.get("evidence")
        if not (isinstance(ev, list) and len(ev) == 3):
            errors.append(f"{path.name}: 'evidence' debe tener 3 entradas")
        else:
            ev_ids = [e.get("id") if isinstance(e, dict) else None for e in ev]
            if sorted(map(str, ev_ids)) != sorted(map(str, ids_en)):
                errors.append(f"{path.name}: los id de 'evidence' no coinciden con las noticias")
    return (year, week, data)


def main():
    errors = []
    weeks = []
    seen_ids = {}
    for p in sorted(WEEKS.glob("*.json")):
        r = load_week(p, errors)
        if r:
            weeks.append(r)
            for it in r[2]["en"]:
                if isinstance(it, dict):
                    if it.get("id") in seen_ids:
                        errors.append(f"{p.name}: id '{it.get('id')}' ya usado en {seen_ids[it.get('id')]}")
                    seen_ids[it.get("id")] = p.name
    if not weeks:
        errors.append("no hay semanas en weeks/")
    if errors:
        print("ERROR")
        for e in errors:
            print(" -", e)
        sys.exit(1)

    weeks.sort(key=lambda x: (x[0], x[1]), reverse=True)
    payload = {
        "en": [{"w": d["w"], "d": d["d_en"], "items": d["en"]} for _, _, d in weeks],
        "es": [{"w": d["w"], "d": d["d_es"], "items": d["es"]} for _, _, d in weeks],
    }
    updated = datetime.date.today().isoformat()
    if OUT.exists():
        try:
            old = json.loads(OUT.read_text(encoding="utf-8"))
            if old.get("weeks") == payload:
                updated = old.get("updated", updated)
        except Exception:  # noqa: BLE001
            pass
    out = {"updated": updated, "weeks": payload}
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    y, w, _ = weeks[0]
    print(f"OK · {len(weeks)} semanas · última {w} · {y} · radar.json actualizado {updated}")


if __name__ == "__main__":
    main()
