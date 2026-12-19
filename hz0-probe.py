#!/usr/bin/env python3
"""HZ0: una sola lectura API Kaggle (desintel/voicebox-x-cpu).
Credencial solo por ruta ~/.kaggle/testing-accounts.json (indice 0=desintel).
Si hay permiso: censo 75 + relanzamiento via repush existente.
Si deniega: sin censo 75 ni relanzamiento (regla del relevo)."""
import json, os, time
from datetime import datetime, timezone
from pathlib import Path
OUT = Path(__file__).resolve().parent
accounts = json.loads((Path.home() / ".kaggle" / "testing-accounts.json").read_text())
for var in ("KAGGLE_USERNAME", "KAGGLE_KEY"):
    os.environ.pop(var, None)
os.environ["KAGGLE_API_TOKEN"] = accounts[0]["kgat"]
started = time.time()
result = {"ts_utc": datetime.now(timezone.utc).isoformat(),
          "target": "desintel/voicebox-x-cpu", "lecturas": 1}
try:
    from kaggle.api.kaggle_api_extended import KaggleApi
    api = KaggleApi()
    api.authenticate()
    data = api.kernels_status("desintel/voicebox-x-cpu")
    if hasattr(data, "to_dict"):
        data = data.to_dict()
    if isinstance(data, str):
        try:
            data = json.loads(data)
        except Exception:
            data = {"raw": data[:200]}
    result.update(ok=True, s=round(time.time() - started, 1), data=data)
except Exception as exc:
    result.update(ok=False, s=round(time.time() - started, 1),
                  error=f"{type(exc).__name__}: {str(exc)[:300]}")
(OUT / "hz0-probe.json").write_text(json.dumps(result, indent=1))
print(json.dumps(result))
print("HZ0_DONE")
