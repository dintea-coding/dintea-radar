#!/usr/bin/env python3
"""Importa a weeks/ las semanas que ya estaban publicadas en la web.

Uso:  python3 tools/import_site.py ruta/radar.json
Lee el radar.json de la web (formato {"updated", "weeks": {"en": [...], "es": [...]}})
y crea weeks/AAAA-wNN.json para cada semana que todavía no exista. No sobrescribe nada.
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
WEEKS = ROOT / "weeks"


def main(src):
    data = json.loads(pathlib.Path(src).read_text(encoding="utf-8"))
    site_date = data.get("updated", "")
    en = data["weeks"]["en"]
    es = {w["w"]: w for w in data["weeks"]["es"]}
    WEEKS.mkdir(exist_ok=True)
    created = 0
    for wk in en:
        m = re.match(r"^(\d{1,2}) · (\d{4})$", wk["w"])
        if not m:
            print("semana con formato desconocido:", wk["w"])
            continue
        week, year = int(m.group(1)), int(m.group(2))
        path = WEEKS / f"{year}-w{week:02d}.json"
        if path.exists():
            continue
        e = es[wk["w"]]
        evidence = [
            {
                "id": it["id"],
                "url": it["s"][1],
                "fact": "Semana importada de la web (assets/radar.json); verificada cuando se publicó.",
                "checked": site_date,
            }
            for it in wk["items"]
        ]
        out = {"w": wk["w"], "d_en": wk["d"], "d_es": e["d"],
               "en": wk["items"], "es": e["items"], "evidence": evidence}
        path.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        created += 1
        print("creada", path.name)
    print(f"{created} semanas importadas")


if __name__ == "__main__":
    main(sys.argv[1])
