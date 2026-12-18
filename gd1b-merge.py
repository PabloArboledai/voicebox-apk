#!/usr/bin/env python3
"""GD1b: inserta suplemento desintel (gd1-desintel.json, cuenta 0 que colgo en GD1)
en gd1-censo.json y recomputa resumen/targets/ok/diff_vs_gc1. Honesto: GD1 fue
65/65 en 1500.3s con desintel TIMEOUT900+600; el suplemento es lectura posterior."""
import json
from collections import Counter
from pathlib import Path

BASE = Path.home() / "workspace/voicebox-apk"
AUDIO = BASE / "audios/continuo-kaggle"
censo = json.loads((BASE / "gd1-censo.json").read_text())
des = json.loads((BASE / "gd1-desintel.json").read_text().strip().splitlines()[-1])
assert des["cuenta"] == "desintel"
censo["cuentas"] = [des] + [c for c in censo["cuentas"] if c["cuenta"] != "desintel"]
order = ["desintel", "descargaintelectual", "felipeoctavi0", "eduardolicatero",
         "miguelmartinez119", "pabloalboreda", "descargaintelectual7"]
censo["cuentas"].sort(key=lambda c: order.index(c["cuenta"]))


def status(entry):
    if not entry.get("ok"):
        return "ERROR_CALL"
    return (entry.get("data") or {}).get("status") or "QUEUED"


resumen = {}
for wave, sec in (("w", "kernels_w"), ("x", "kernels_x")):
    resumen[wave] = dict(Counter(status(c[sec][s]) for c in censo["cuentas"] for s in c[sec]))
resumen["y"] = dict(Counter(status(censo["principal"]["kernels_y"][s])
                            for s in censo["principal"]["kernels_y"]))
resumen["kmap"] = dict(Counter(status(c["kmap_solo_lectura"]) for c in censo["cuentas"]))
resumen["quota_ok"] = sum(c["quota"]["ok"] for c in censo["cuentas"]) + bool(censo["principal"]["quota"]["ok"])
censo["resumen"] = resumen
censo["targets"] = sum(1 + sum(len(c[s]) for s in c if s.startswith("kernels_")) + 1
                       for c in censo["cuentas"]) + 1 + len(censo["principal"]["kernels_y"])
censo["ok"] = sum(c["quota"]["ok"] + sum(e["ok"] for s in c if s.startswith("kernels_")
                  for e in c[s].values()) + c["kmap_solo_lectura"]["ok"]
                  for c in censo["cuentas"]) + censo["principal"]["quota"]["ok"] \
    + sum(e["ok"] for e in censo["principal"]["kernels_y"].values())
prev = json.loads((BASE / "gc1-censo.json").read_text())
prev_map = {}
for c in prev["cuentas"]:
    for sec in ("kernels_w", "kernels_x"):
        for s, e in c[sec].items():
            prev_map[(c["cuenta"], s)] = status(e)
diff = []
for c in censo["cuentas"]:
    for sec in ("kernels_w", "kernels_x"):
        for s, e in c[sec].items():
            old, new = prev_map.get((c["cuenta"], s)), status(e)
            if old != new:
                diff.append(f"{c['cuenta']} {s} {old} -> {new}")
censo["diff_vs_gc1"] = diff
wavs = sorted(AUDIO.glob("*/*.wav"))
censo["wav"] = {"count": len(wavs), "bytes": sum(w.stat().st_size for w in wavs),
                "riff": sum(1 for w in wavs if open(w, "rb").read(12)[8:12] == b"WAVE"),
                "markers": len(list(AUDIO.glob("*/.descargado"))),
                "espera": sorted(p.parent.name for p in AUDIO.glob("*/.espera-descarga")),
                "part": len(list(AUDIO.glob("*/*.part"))),
                "zero": sum(1 for w in wavs if w.stat().st_size == 0)}
censo["nota_gd1b"] = "GD1 65/65 (desintel TIMEOUT900+600) + suplemento desintel posterior = 75 targets"
(BASE / "gd1-censo.json").write_text(json.dumps(censo, indent=1))
print("GD1B targets", censo["targets"], "ok", censo["ok"])
print("RESUMEN", json.dumps(resumen))
print("WAV", json.dumps(censo["wav"]))
print("DIFF_vs_gc1", json.dumps(diff))
q = (des["quota"].get("data") or {})
print("desintel quota_ok", des["quota"]["ok"],
      "gpu_used", (q.get("gpuQuota") or {}).get("timeUsed"),
      "tpu_used", (q.get("tpuQuota") or {}).get("timeUsed"),
      "refresh", q.get("quotaRefreshTime"))
print("GD1B_DONE")
