#!/usr/bin/env python3
"""GA4 estado puntual post-censo (SDK solo lectura): COMPLETE nuevo pablo x-cpu2 + relanzados GA."""
import json, os
from pathlib import Path

TESTING = ["desintel", "descargaintelectual", "felipeoctavi0", "eduardolicatero",
           "miguelmartinez119", "pabloalboreda", "descargaintelectual7"]
CHECKS = [("pabloalboreda", "voicebox-x-cpu2"),
          ("descargaintelectual", "voicebox-x-cpu"),
          ("felipeoctavi0", "voicebox-x-tpu"),
          ("eduardolicatero", "voicebox-x-tpu")]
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
(Path.home() / "workspace/voicebox-apk/ga4-status.json").write_text(json.dumps(out, indent=1))
print("GA4_DONE")
