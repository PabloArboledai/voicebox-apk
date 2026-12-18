#!/usr/bin/env python3
"""GU1 censo efectivo sin martillar API: probe GU0 (1 lectura, Permission
'kernels.get' denied) + gq1-censo.json (efectivo GQ, base gq1 efectivo).
Tokens revisados solo por ruta ~/.kaggle/ (600, 7 KGAT unicos 37 chars +
principal fernandocarrerar), valores nunca en salida.
kmap solo lectura, intacto, nunca tocado/cancelado."""
import json
from datetime import datetime, timezone
from pathlib import Path
BASE = Path.home() / "workspace/voicebox-apk"

def wav_fresh():
    AUDIO = BASE / "audios/continuo-kaggle"
    wavs = sorted(AUDIO.glob("*/*.wav"))
    return {"count": len(wavs), "bytes": sum(w.stat().st_size for w in wavs),
            "riff": sum(1 for w in wavs if open(w,"rb").read(12)[8:12]==b"WAVE"),
            "markers": len(list(AUDIO.glob("*/.descargado"))),
            "espera": sorted(x.parent.name for x in AUDIO.glob("*/.espera-descarga")),
            "part": len(list(AUDIO.glob("*/*.part"))),
            "zero": sum(1 for w in wavs if w.stat().st_size==0)}

gm = json.loads((BASE / "gq1-censo.json").read_text())
probe = json.loads((BASE / "gu0-probe.json").read_text())
result = {"ts_utc": datetime.now(timezone.utc).isoformat(),
          "probe_gu0": probe,
          "tokens_ruta": "~/.kaggle/testing-accounts.json 600, 13 entradas, idx0-6 kgat KGAT_ 37 chars 7/7 unicos; ~/.kaggle/kaggle.json 600 principal fernandocarrerar key 32 chars; valores nunca impresos",
          "api": f"responde en {probe['s']}s pero Permission kernels.get denied (gq0 {probe['ts_utc']}); 401/403 desde 15:48 UTC segun repush; sin censo SDK fresco (censo solo si permiso), no se martilla",
          "base_gq1": {"ts_utc": gm["ts_utc"], "resumen_efectivo": gm["resumen_efectivo"]},
          "resumen_efectivo": gm["resumen_efectivo"], "quota_8": gm["quota_8"],
          "wav": wav_fresh(), "diff_vs_gc1": gm["diff_vs_gc1"]}
(BASE / "gu1-censo.json").write_text(json.dumps(result, indent=1))
print("GU1", result["ts_utc"], "probe", probe["s"], "s kernels.get denied")
print("RESUMEN_EFECTIVO", json.dumps(result["resumen_efectivo"]))
print("WAV", json.dumps(result["wav"]))
for u, q in gm["quota_8"].items():
    d = q["data"] or {}
    print(u, q["fuente"], "gpu_used", (d.get("gpuQuota") or {}).get("timeUsed"),
          "gpu_total", (d.get("gpuQuota") or {}).get("totalTimeAllowed"),
          "tpu_used", (d.get("tpuQuota") or {}).get("timeUsed"),
          "tpu_total", (d.get("tpuQuota") or {}).get("totalTimeAllowed"),
          "refresh", d.get("quotaRefreshTime"))
print("GU1_DONE")
