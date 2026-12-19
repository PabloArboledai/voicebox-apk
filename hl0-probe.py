#!/usr/bin/env python3
"""HL0 una sola lectura API Kaggle: desintel/voicebox-x-cpu status.
Credenciales solo por ruta ~/.kaggle/testing-accounts.json, nunca valores.
Si responde con permiso: censo 75 + relanza desintel x-cpu via repush.
Si deniega: sin censo 75 ni relanzamiento (regla relevo HL).
"""
import json, os, time
from datetime import datetime, timezone
from pathlib import Path
BASE = Path.home() / "workspace/voicebox-apk"
accts = json.loads((Path.home() / ".kaggle/testing-accounts.json").read_text())
os.environ.pop("KAGGLE_USERNAME", None); os.environ.pop("KAGGLE_KEY", None)
os.environ["KAGGLE_API_TOKEN"] = accts[0]["kgat"]
t0 = time.time()
result = {"ts_utc": datetime.now(timezone.utc).isoformat(),
          "target": "desintel/voicebox-x-cpu", "lecturas": 1}
try:
    from kaggle.api.kaggle_api_extended import KaggleApi
    api = KaggleApi(); api.authenticate()
    data = api.kernels_status("desintel/voicebox-x-cpu")
    if hasattr(data, "to_dict"):
        data = data.to_dict()
    if isinstance(data, str):
        try: data = json.loads(data)
        except Exception: data = {"raw": data[:200]}
    result.update(ok=True, s=round(time.time()-t0,1), data=data)
except Exception as e:
    result.update(ok=False, s=round(time.time()-t0,1),
                  error=f"{type(e).__name__}: {str(e)[:300]}")
(BASE / "hl0-probe.json").write_text(json.dumps(result, indent=1))
print(json.dumps(result))
print("HL0_DONE")
