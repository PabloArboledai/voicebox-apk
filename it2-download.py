#!/usr/bin/env python3
"""IT2 barrido descarga X+Y: marker/wav/espera fresco; COMPLETE sin marker=pendiente."""
import json
from pathlib import Path
OUT=Path(__file__).resolve().parent; AUDIO=OUT/"audios/continuo-kaggle"
base=json.loads((OUT/"is2-download.json").read_text()); rows=[]
for row in base["rows"]:
    f=AUDIO/f"{row['cuenta']}-{row['kernel']}"
    marker=(f/".descargado").exists(); espera=(f/".espera-descarga").exists()
    wav=len(list(f.glob("*.wav"))) if f.exists() else 0
    rows.append({"cuenta":row["cuenta"],"kernel":row["kernel"],"status":row["status"],"marker":marker,"wav":wav,"espera":espera})
    print(row["cuenta"],row["kernel"],row["status"],"marker" if marker else "-","wav",wav,"espera" if espera else "-")
pend=[r for r in rows if r["status"]=="COMPLETE" and not r["marker"]]
res={"candidatos":len(rows),"complete_sin_marker":len(pend),"pendientes_reales":len(pend),"rows":rows}
(OUT/"it2-download.json").write_text(json.dumps(res,indent=1))
print(f"IT2_DONE candidatos {len(rows)} complete_sin_marker {len(pend)} pendientes_reales {len(pend)}")
