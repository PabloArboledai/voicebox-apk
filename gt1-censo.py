#!/usr/bin/env python3
"""GT1 censo efectivo sin API: base gq1 + wav frescos. kmap solo lectura intacto."""
import json
from datetime import datetime, timezone
from pathlib import Path
BASE = Path.home() / "workspace/voicebox-apk"
OUT = Path.home() / "workspace/gt-voicebox-20261218"
AUDIO = BASE / "audios/continuo-kaggle"
wavs = sorted(AUDIO.glob("*/*.wav"))
wav = {"count": len(wavs), "bytes": sum(w.stat().st_size for w in wavs),
       "riff": sum(1 for w in wavs if open(w, "rb").read(12)[8:12] == b"WAVE"),
       "markers": len(list(AUDIO.glob("*/.descargado"))),
       "espera": sorted(x.parent.name for x in AUDIO.glob("*/.espera-descarga")),
       "part": len(list(AUDIO.glob("*/*.part"))),
       "zero": sum(1 for w in wavs if w.stat().st_size == 0)}
gq = json.loads((BASE / "gq1-censo.json").read_text())
probe = json.loads((OUT / "gt0-probe.json").read_text())
result = {"ts_utc": datetime.now(timezone.utc).isoformat(), "probe_gt0": probe,
          "api": f"responde en {probe['s']}s pero Permission kernels.get denied; 401/403 desde 15:48 UTC; sin censo 75 ni relanzamiento (regla relevo)",
          "base_gq1": {"ts_utc": gq["ts_utc"], "resumen_efectivo": gq["resumen_efectivo"]},
          "resumen_efectivo": gq["resumen_efectivo"], "quota_8": gq["quota_8"], "wav": wav}
(OUT / "gt1-censo.json").write_text(json.dumps(result, indent=1))
print("GT1", result["ts_utc"], "probe", probe["s"], "s kernels.get denied")
print("RESUMEN_EFECTIVO", json.dumps(result["resumen_efectivo"]))
print("WAV", json.dumps(wav))
for u, q in gq["quota_8"].items():
    d = q["data"] or {}
    print(u, q["fuente"], "gpu_used", (d.get("gpuQuota") or {}).get("timeUsed"),
          "gpu_total", (d.get("gpuQuota") or {}).get("totalTimeAllowed"),
          "tpu_used", (d.get("tpuQuota") or {}).get("timeUsed"),
          "tpu_total", (d.get("tpuQuota") or {}).get("totalTimeAllowed"),
          "refresh", d.get("quotaRefreshTime"))
print("GT1_DONE")
