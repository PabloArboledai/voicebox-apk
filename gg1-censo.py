#!/usr/bin/env python3
"""GG1 censo efectivo sin martillar API: probe GG0 (1 lectura, timeout 120s rc=124)
+ gf1-censo.json (efectivo GF, base gd1 15:41 UTC) + logs vigilante/repush GG.
kmap solo lectura, intacto, nunca tocado/cancelado."""
import json
from datetime import datetime, timezone
from pathlib import Path
BASE = Path.home() / "workspace/voicebox-apk"
ge = json.loads((BASE / "gf1-censo.json").read_text())
result = {"ts_utc": datetime.now(timezone.utc).isoformat(),
          "probe_gg0": {"target": "desintel/voicebox-x-cpu", "lecturas": 1,
                        "resultado": "timeout 120s rc=124, sin respuesta (gg0-probe.log vacio)",
                        "api": "401/403 desde 15:48 UTC segun repush (log mtime 17:37:55 UTC, PUSH_DONE 28) y vigilante rc=1 CICLO 5 17:34:09 / CICLO 6 17:50:52 UTC, no recuperada"},
          "base_gf1": {"ts_utc": ge["ts_utc"], "resumen_efectivo": ge["resumen_efectivo"]},
          "resumen_efectivo": ge["resumen_efectivo"], "quota_8": ge["quota_8"],
          "wav": ge["wav"], "diff_vs_gc1": ge["diff_vs_gc1"]}
(BASE / "gg1-censo.json").write_text(json.dumps(result, indent=1))
print("GG1", result["ts_utc"], "probe timeout120 rc124")
print("RESUMEN_EFECTIVO", json.dumps(result["resumen_efectivo"]))
print("WAV", json.dumps(ge["wav"]))
for u, q in ge["quota_8"].items():
    d = q["data"] or {}
    print(u, q["fuente"], "gpu_used", (d.get("gpuQuota") or {}).get("timeUsed"),
          "gpu_total", (d.get("gpuQuota") or {}).get("totalTimeAllowed"),
          "tpu_used", (d.get("tpuQuota") or {}).get("timeUsed"),
          "tpu_total", (d.get("tpuQuota") or {}).get("totalTimeAllowed"),
          "refresh", d.get("quotaRefreshTime"))
print("GG1_DONE")
