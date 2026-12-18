#!/usr/bin/env python3
"""FZ2 barrido descarga: candidatos X28+Y4 desde fz1-censo.json vs destino local.
No descarga duplicado: si COMPLETE ya tiene marker o 18 wav, pendiente real = 0.
La descarga la hace el vigilante existente; este barrido solo verifica.
"""
import json
from pathlib import Path

BASE = Path.home() / "workspace/voicebox-apk"
AUDIO = BASE / "audios/continuo-kaggle"
censo = json.loads((BASE / "fz1-censo.json").read_text())


def st(e):
    return (e.get("data") or {}).get("status") or "QUEUED"


rows = []
for c in censo["cuentas"]:
    for slug, e in c["kernels_x"].items():
        rows.append((c["cuenta"], slug, st(e)))
for slug, e in censo["principal"]["kernels_y"].items():
    rows.append((censo["principal"]["cuenta"], slug, st(e)))

out = []
for user, slug, status in rows:
    d = AUDIO / f"{user}-{slug}"
    wav = len(list(d.glob("*.wav"))) if d.exists() else 0
    marker = (d / ".descargado").exists()
    espera = (d / ".espera-descarga").exists()
    print(user, slug, status, "marker" if marker else "-", "wav", wav,
          "espera" if espera else "-")
    out.append({"cuenta": user, "kernel": slug, "status": status,
                "marker": marker, "wav": wav, "espera": espera})
complete_sin_marker = [r for r in out if r["status"] == "COMPLETE" and not r["marker"]]
pendientes = [r for r in complete_sin_marker if r["wav"] < 18]
result = {"candidatos": len(out), "complete_sin_marker": len(complete_sin_marker),
          "pendientes_reales": len(pendientes), "rows": out}
(BASE / "fz2-download.json").write_text(json.dumps(result, indent=1))
print(f"FZ2_DONE candidatos {len(out)} complete_sin_marker {len(complete_sin_marker)} "
      f"pendientes_reales {len(pendientes)}")
