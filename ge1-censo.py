#!/usr/bin/env python3
"""GE1 censo efectivo sin martillar API: probe GE0 (1 lectura, timeout 180s)
+ gd1-censo.json (65 targets, 15:41 UTC, desintel sin lectura) + estado desintel
por vigilante CICLO 4 GD + cuota desintel gc1. kmap solo lectura, intacto.
"""
import json
from datetime import datetime, timezone
from pathlib import Path
BASE = Path.home() / "workspace/voicebox-apk"
gd = json.loads((BASE / "gd1-censo.json").read_text())
gc = json.loads((BASE / "gc1-censo.json").read_text())
# desintel efectivo GD: W 3C+1Q, X cpu COMPLETE/tpu RUNNING/cpu2 RUNNING/gpu QUEUED
resumen = {"w": {"COMPLETE": 21, "QUEUED": 7},
           "x": {"RUNNING": 19, "QUEUED": 8, "COMPLETE": 1},
           "y": gd["resumen"]["y"], "kmap": {"ERROR": 7}, "quota_ok": 8}
quota = {}
for c in gd["cuentas"] + [gd["principal"]]:
    quota[c["cuenta"]] = {"fuente": "gd1 2026-12-18T15:41Z", "ok": c["quota"]["ok"],
                          "data": c["quota"].get("data")}
des = [c for c in gc["cuentas"] if c["cuenta"] == "desintel"][0]
quota["desintel"] = {"fuente": "gc1 2026-12-18T13:51Z (gd1 sin lectura, timeout+401/403)",
                     "ok": des["quota"]["ok"], "data": des["quota"].get("data")}
result = {"ts_utc": datetime.now(timezone.utc).isoformat(),
          "probe_ge0": {"target": "desintel/voicebox-x-cpu", "lecturas": 1,
                        "resultado": "timeout 180s rc=124, sin respuesta (ge0-probe.log vacio)",
                        "api": "401/403 desde 15:48 UTC segun repush/vigilante, no recuperada"},
          "base_gd1": {"ts_utc": gd["ts_utc"], "targets": gd["targets"], "ok": gd["ok"],
                       "resumen_6testing_mas_principal": gd["resumen"]},
          "resumen_efectivo": resumen, "quota_8": quota, "wav": gd["wav"],
          "diff_vs_gc1": gd["diff_vs_gc1"]}
(BASE / "ge1-censo.json").write_text(json.dumps(result, indent=1))
print("GE1", result["ts_utc"], "probe timeout180 rc124")
print("RESUMEN_EFECTIVO", json.dumps(resumen))
print("WAV", json.dumps(gd["wav"]))
for u, q in quota.items():
    d = q["data"] or {}
    print(u, q["fuente"], "gpu_used", (d.get("gpuQuota") or {}).get("timeUsed"),
          "gpu_total", (d.get("gpuQuota") or {}).get("totalTimeAllowed"),
          "tpu_used", (d.get("tpuQuota") or {}).get("timeUsed"),
          "tpu_total", (d.get("tpuQuota") or {}).get("totalTimeAllowed"),
          "refresh", d.get("quotaRefreshTime"))
print("GE1_DONE")
