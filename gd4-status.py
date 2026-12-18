#!/usr/bin/env python3
"""GD4 estado puntual post-censo (SDK solo lectura): COMPLETE GD miguelmartinez119 x-cpu2, descargaintelectual7 x-tpu, descargaintelectual x-cpu2, desintel x-cpu + eduardolicatero x-cpu (relevo GC)."""
import json, os
from pathlib import Path

TESTING = ["desintel", "descargaintelectual", "felipeoctavi0", "eduardolicatero",
           "miguelmartinez119", "pabloalboreda", "descargaintelectual7"]
CHECKS = [("miguelmartinez119", "voicebox-x-cpu2"),
          ("descargaintelectual7", "voicebox-x-tpu"),
          ("descargaintelectual", "voicebox-x-cpu2"),
          ("desintel", "voicebox-x-cpu"),
          ("eduardolicatero", "voicebox-x-cpu")]
accts = json.loads((Path.home() / ".kaggle/testing-accounts.json").read_text())
os.environ.pop("KAGGLE_USERNAME", None); os.environ.pop("KAGGLE_KEY", None)
from kaggle.api.kaggle_api_extended import KaggleApi

out = {}
for user, slug in CHECKS:
    os.environ["KAGGLE_API_TOKEN"] = accts[TESTING.index(user)]["kgat"]
    api = KaggleApi(); api.authenticate()
    data = api.kernels_status(f"{user}/{slug}")
    if hasattr(data, "to_dict"):
        data = data.to_dict()
    status = (data or {}).get("status") or "QUEUED"
    print(user, slug, status)
    out[f"{user}/{slug}"] = status
(Path.home() / "workspace/voicebox-apk/gd4-status.json").write_text(json.dumps(out, indent=1))
print("GD4_DONE")
