#!/usr/bin/env python3
"""KF0: una sola lectura API Kaggle primero (desintel/voicebox-x-cpu). Credencial solo por ruta, nunca impresa."""
import json, os, time
from datetime import datetime, timezone
from pathlib import Path
OUT = Path(__file__).resolve().parent
accounts = json.loads((Path.home() / ".kaggle" / "testing-accounts.json").read_text())
os.environ.pop("KAGGLE_USERNAME", None); os.environ.pop("KAGGLE_KEY", None)
os.environ["KAGGLE_API_TOKEN"] = accounts[0]["kgat"]
t0 = time.time()
r = {"ts_utc": datetime.now(timezone.utc).isoformat(), "target": "desintel/voicebox-x-cpu", "lecturas": 1}
try:
    from kaggle.api.kaggle_api_extended import KaggleApi
    api = KaggleApi(); api.authenticate()
    d = api.kernels_status("desintel/voicebox-x-cpu")
    if hasattr(d, "to_dict"): d = d.to_dict()
    if isinstance(d, str):
        try: d = json.loads(d)
        except Exception: d = {"raw": d[:200]}
    r.update(ok=True, s=round(time.time() - t0, 1), data=d)
except Exception as e:
    r.update(ok=False, s=round(time.time() - t0, 1), error=f"{type(e).__name__}: {str(e)[:300]}")
(OUT / "kf0-probe.json").write_text(json.dumps(r, indent=1))
print(json.dumps(r)); print("KF0_DONE")
