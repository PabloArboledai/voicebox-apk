#!/usr/bin/env python3
"""GW2 barrido descarga: X28+Y4 efectivos (gd1 24+4 + desintel X4 por vigilante GD)
vs destino local. No descarga duplicado; descarga la hace el vigilante existente.
"""
import json
from pathlib import Path
BASE = Path.home() / "workspace/voicebox-apk"
AUDIO = BASE / "audios/continuo-kaggle"
gd = json.loads((BASE / "gd1-censo.json").read_text())
def st(e): return (e.get("data") or {}).get("status") or "QUEUED"
rows = [(c["cuenta"], s, st(e)) for c in gd["cuentas"] for s, e in c["kernels_x"].items()]
rows += [("desintel", "voicebox-x-cpu", "COMPLETE"), ("desintel", "voicebox-x-cpu2", "RUNNING"),
         ("desintel", "voicebox-x-gpu", "QUEUED"), ("desintel", "voicebox-x-tpu", "RUNNING")]
rows += [(gd["principal"]["cuenta"], s, st(e)) for s, e in gd["principal"]["kernels_y"].items()]
out = []
for user, slug, status in rows:
    d = AUDIO / f"{user}-{slug}"
    wav = len(list(d.glob("*.wav"))) if d.exists() else 0
    marker = (d / ".descargado").exists(); espera = (d / ".espera-descarga").exists()
    print(user, slug, status, "marker" if marker else "-", "wav", wav, "espera" if espera else "-")
    out.append({"cuenta": user, "kernel": slug, "status": status, "marker": marker, "wav": wav, "espera": espera})
csm = [r for r in out if r["status"] == "COMPLETE" and not r["marker"]]
pend = [r for r in csm if r["wav"] < 18]
result = {"candidatos": len(out), "complete_sin_marker": len(csm), "pendientes_reales": len(pend), "rows": out}
(BASE / "gw2-download.json").write_text(json.dumps(result, indent=1))
print(f"GW2_DONE candidatos {len(out)} complete_sin_marker {len(csm)} pendientes_reales {len(pend)}")
