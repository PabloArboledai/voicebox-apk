#!/usr/bin/env python3
"""GH1 censo efectivo sin martillar API: probe GH0 (1 lectura, 29.0s, Permission
'kernels.get' denied) + gg1-censo.json (efectivo GG, base gd1 15:41 UTC).
kmap solo lectura, intacto, nunca tocado/cancelado."""
import json
from datetime import datetime, timezone
from pathlib import Path
BASE = Path.home() / "workspace/voicebox-apk"
gg = json.loads((BASE / "gg1-censo.json").read_text())
probe = json.loads((BASE / "gh0-probe.json").read_text())
result = {"ts_utc": datetime.now(timezone.utc).isoformat(),
          "probe_gh0": probe,
          "api": "responde en 29.0s pero Permission kernels.get denied (gh0 18:34:00 UTC); 401/403 desde 15:48 UTC segun repush PUSH_DONE 28 18:21 UTC; sin censo SDK fresco, no se martilla",
          "base_gg1": {"ts_utc": gg["ts_utc"], "resumen_efectivo": gg["resumen_efectivo"]},
          "resumen_efectivo": gg["resumen_efectivo"], "quota_8": gg["quota_8"],
          "wav": gg["wav"], "diff_vs_gc1": gg["diff_vs_gc1"]}
(BASE / "gh1-censo.json").write_text(json.dumps(result, indent=1))
print("GH1", result["ts_utc"], "probe 29.0s kernels.get denied")
print("RESUMEN_EFECTIVO", json.dumps(result["resumen_efectivo"]))
print("WAV", json.dumps(gg["wav"]))
for u, q in gg["quota_8"].items():
    d = q["data"] or {}
    print(u, q["fuente"], "gpu_used", (d.get("gpuQuota") or {}).get("timeUsed"),
          "gpu_total", (d.get("gpuQuota") or {}).get("totalTimeAllowed"),
          "tpu_used", (d.get("tpuQuota") or {}).get("timeUsed"),
          "tpu_total", (d.get("tpuQuota") or {}).get("totalTimeAllowed"),
          "refresh", d.get("quotaRefreshTime"))
print("GH1_DONE")
