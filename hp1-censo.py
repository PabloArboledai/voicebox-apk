#!/usr/bin/env python3
"""HP1 censo efectivo sin API (probe HP0 denegado): base HO1 + wav en fresco.
kmap solo lectura, nunca tocado. Cuota 8 arrastrada de HO1 (sin lectura fresca)."""
import json
from datetime import datetime, timezone
from pathlib import Path
OUT = Path(__file__).resolve().parent
VB = Path.home() / "workspace/voicebox-apk"
AUDIO = VB / "audios/continuo-kaggle"
probe = json.loads((OUT / "hp0-probe.json").read_text())
base = json.loads((Path.home() / "workspace/ho-voicebox-20261218/ho1-censo.json").read_text())
wavs = sorted(AUDIO.glob("*/*.wav"))
riff = zero = 0
total_bytes = 0
for wav in wavs:
    size = wav.stat().st_size
    total_bytes += size
    if size == 0:
        zero += 1
    with wav.open("rb") as fh:
        head = fh.read(12)
    if len(head) == 12 and head[:4] == b"RIFF" and head[8:12] == b"WAVE":
        riff += 1
markers = len(list(AUDIO.glob("*/.descargado")))
espera = sorted(p.parent.name for p in AUDIO.glob("*/.espera-descarga"))
part = len(list(AUDIO.rglob("*.part")))
wav = {"count": len(wavs), "bytes": total_bytes, "riff": riff,
       "markers": markers, "espera": espera, "part": part, "zero": zero}
result = {
    "ts_utc": datetime.now(timezone.utc).isoformat(),
    "probe_ho0": probe,
    "api": f"probe hp0 ok={probe['ok']} en {probe['s']}s ({probe['ts_utc']}); "
           "401/403 desde 2026-12-18 15:48 UTC segun repush; "
           "sin censo 75 SDK si deniega (solo si permiso), no se martilla",
    "base_ho1": {"ts_utc": base["ts_utc"], "resumen_efectivo": base["resumen_efectivo"]},
    "resumen_efectivo": base["resumen_efectivo"],
    "quota_8": base["quota_8"],
    "wav": wav,
}
(OUT / "hp1-censo.json").write_text(json.dumps(result, indent=1))
print(f"HP1 {result['ts_utc']} probe {probe['s']} s ok {probe['ok']}")
print("RESUMEN_EFECTIVO", json.dumps(result["resumen_efectivo"]))
print("WAV", json.dumps(wav))
for account, quota in result["quota_8"].items():
    data = quota.get("data") or {}
    gpu = data.get("gpuQuota") or {}
    tpu = data.get("tpuQuota") or {}
    print(account, quota.get("fuente"), "gpu_used", gpu.get("timeUsed"),
          "gpu_total", gpu.get("totalTimeAllowed"), "tpu_used", tpu.get("timeUsed"),
          "tpu_total", tpu.get("totalTimeAllowed"),
          "refresh", data.get("quotaRefreshTime"))
print("HP1_DONE")
