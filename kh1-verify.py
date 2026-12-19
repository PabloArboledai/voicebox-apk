#!/usr/bin/env python3
"""KH1: sha256 contra manifest-x.json en COMPLETE X conocidos + totales wav en fresco (solo lectura local)."""
import hashlib, json
from pathlib import Path
OUT = Path(__file__).resolve().parent
AUDIO = OUT / "audios/continuo-kaggle"
TARGETS = ["miguelmartinez119-voicebox-x-cpu2", "descargaintelectual7-voicebox-x-tpu",
           "descargaintelectual-voicebox-x-cpu2", "desintel-voicebox-x-cpu"]
targets = {}
for name in TARGETS:
    f = AUDIO / name
    jobs = json.loads((f / "manifest-x.json").read_text()).get("jobs", [])
    ok = 0; bad = []
    for j in jobs:
        w = f / f"{j['name']}.wav"
        if not w.exists(): bad.append(j["name"] + ":missing"); continue
        if hashlib.sha256(w.read_bytes()).hexdigest() == j.get("sha256"): ok += 1
        else: bad.append(j["name"] + ":sha")
    targets[name] = {"sha_ok": ok, "sha_total": len(jobs), "marker": (f / ".descargado").exists(),
                     "wav": len(list(f.glob("*.wav"))), "bad": bad}
    print(name, ok, "/", len(jobs), "marker", targets[name]["marker"], "wav", targets[name]["wav"], "bad", bad)
wavs = sorted(AUDIO.glob("*/*.wav")); riff = zero = tb = 0
for w in wavs:
    s = w.stat().st_size; tb += s; zero += s == 0
    h = w.open("rb").read(12); riff += len(h) == 12 and h[:4] == b"RIFF" and h[8:12] == b"WAVE"
totals = {"wav": len(wavs), "bytes": tb, "riff": riff,
          "markers": len(list(AUDIO.glob("*/.descargado"))),
          "espera": sorted(p.parent.name for p in AUDIO.glob("*/.espera-descarga")),
          "part": len(list(AUDIO.rglob("*.part"))), "zero": zero}
(OUT / "kh1-verify.json").write_text(json.dumps({"targets": targets, "totals": totals}, indent=1))
print("TOTAL", json.dumps(totals)); print("KH1_DONE")
