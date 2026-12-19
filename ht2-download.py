#!/usr/bin/env python3
"""HT2 barrido descarga X+Y: candidatos de HS2, marker/wav/espera en fresco.
COMPLETE sin marker = pendiente real (lo descarga el vigilante, no duplicar)."""
import json
from pathlib import Path
OUT = Path(__file__).resolve().parent
VB = Path.home() / "workspace/voicebox-apk"
AUDIO = VB / "audios/continuo-kaggle"
base = json.loads((Path.home() / "workspace/hp-voicebox-20261218/hp2-download.json").read_text())
rows = []
for row in base["rows"]:
    folder = AUDIO / f"{row['cuenta']}-{row['kernel']}"
    marker = (folder / ".descargado").exists()
    espera = (folder / ".espera-descarga").exists()
    wav = len(list(folder.glob("*.wav"))) if folder.exists() else 0
    rows.append({"cuenta": row["cuenta"], "kernel": row["kernel"],
                 "status": row["status"], "marker": marker,
                 "wav": wav, "espera": espera})
    print(row["cuenta"], row["kernel"], row["status"],
          "marker" if marker else "-", "wav", wav,
          "espera" if espera else "-")
complete_sin_marker = [r for r in rows
                       if r["status"] == "COMPLETE" and not r["marker"]]
result = {"candidatos": len(rows),
          "complete_sin_marker": len(complete_sin_marker),
          "pendientes_reales": len(complete_sin_marker),
          "rows": rows}
(OUT / "ht2-download.json").write_text(json.dumps(result, indent=1))
print(f"HT2_DONE candidatos {len(rows)} "
      f"complete_sin_marker {len(complete_sin_marker)} "
      f"pendientes_reales {len(complete_sin_marker)}")
