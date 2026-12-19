#!/usr/bin/env python3
"""HH1 censo efectivo sin martillar API: probe HH0 (1 lectura) + hg1-censo.json.
Sin permiso no hay censo 75 SDK ni relanzamiento desintel x-cpu.
kmap solo lectura, intacto, nunca tocado/cancelado.
Credenciales solo por ruta ~/.kaggle/, valores nunca en salida."""
import json
from datetime import datetime, timezone
from pathlib import Path
BASE = Path.home() / "workspace/voicebox-apk"

def wav_fresh():
    AUDIO = BASE / "audios/continuo-kaggle"
    wavs = sorted(AUDIO.glob("*/*.wav"))
    return {"count": len(wavs), "bytes": sum(w.stat().st_size for w in wavs),
            "riff": sum(1 for w in wavs if open(w, "rb").read(12)[8:12] == b"WAVE"),
            "markers": len(list(AUDIO.glob("*/.descargado"))),
            "espera": sorted(x.parent.name for x in AUDIO.glob("*/.espera-descarga")),
            "part": len(list(AUDIO.glob("*/*.part"))),
            "zero": sum(1 for w in wavs if w.stat().st_size == 0)}

hg = json.loads((BASE / "hg1-censo.json").read_text())
probe = json.loads((BASE / "hh0-probe.json").read_text())
result = {"ts_utc": datetime.now(timezone.utc).isoformat(),
          "probe_hh0": probe,
          "api": f"probe hh0 ok={probe['ok']} en {probe['s']}s ({probe['ts_utc']}); 401/403 desde 2026-12-18 15:48 UTC segun repush; sin censo 75 SDK si deniega (solo si permiso), no se martilla",
          "base_hg1": {"ts_utc": hg["ts_utc"], "resumen_efectivo": hg["resumen_efectivo"]},
          "resumen_efectivo": hg["resumen_efectivo"], "quota_8": hg["quota_8"],
          "wav": wav_fresh(), "diff_vs_gc1": hg.get("diff_vs_gc1")}
(BASE / "hh1-censo.json").write_text(json.dumps(result, indent=1))
print("HH1", result["ts_utc"], "probe", probe["s"], "s ok", probe["ok"])
print("RESUMEN_EFECTIVO", json.dumps(result["resumen_efectivo"]))
print("WAV", json.dumps(result["wav"]))
for u, q in hg["quota_8"].items():
    d = q["data"] or {}
    print(u, q["fuente"], "gpu_used", (d.get("gpuQuota") or {}).get("timeUsed"),
          "gpu_total", (d.get("gpuQuota") or {}).get("totalTimeAllowed"),
          "tpu_used", (d.get("tpuQuota") or {}).get("timeUsed"),
          "tpu_total", (d.get("tpuQuota") or {}).get("totalTimeAllowed"),
          "refresh", d.get("quotaRefreshTime"))
print("HH1_DONE")
