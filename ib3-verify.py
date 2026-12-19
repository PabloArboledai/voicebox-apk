#!/usr/bin/env python3
"""IB3 verificacion sha256 contra manifest-x.json (4 COMPLETE ventana GD)
+ totales wav en fresco."""
import hashlib, json
from pathlib import Path
OUT = Path(__file__).resolve().parent
VB = Path.home() / "workspace/voicebox-apk"
AUDIO = VB / "audios/continuo-kaggle"
TARGETS = ["miguelmartinez119-voicebox-x-cpu2",
           "descargaintelectual7-voicebox-x-tpu",
           "descargaintelectual-voicebox-x-cpu2",
           "desintel-voicebox-x-cpu"]
targets = {}
for name in TARGETS:
    folder = AUDIO / name
    manifest = json.loads((folder / "manifest-x.json").read_text())
    jobs = manifest.get("jobs", [])
    ok = 0
    bad = []
    for job in jobs:
        wav = folder / f"{job['name']}.wav"
        if not wav.exists():
            bad.append(job["name"] + ":missing")
            continue
        digest = hashlib.sha256(wav.read_bytes()).hexdigest()
        if digest == job.get("sha256"):
            ok += 1
        else:
            bad.append(job["name"] + ":sha")
    marker = (folder / ".descargado").exists()
    wav_count = len(list(folder.glob("*.wav")))
    targets[name] = {"sha_ok": ok, "sha_total": len(jobs),
                     "marker": marker, "wav": wav_count, "bad": bad}
    print(name, ok, "/", len(jobs), "marker", marker, "wav", wav_count, "bad", bad)
wavs = sorted(AUDIO.glob("*/*.wav"))
riff = zero = total_bytes = 0
for wav in wavs:
    size = wav.stat().st_size
    total_bytes += size
    zero += size == 0
    with wav.open("rb") as fh:
        head = fh.read(12)
    riff += len(head) == 12 and head[:4] == b"RIFF" and head[8:12] == b"WAVE"
totals = {"wav": len(wavs), "bytes": total_bytes, "riff": riff,
          "markers": len(list(AUDIO.glob("*/.descargado"))),
          "espera": sorted(p.parent.name for p in AUDIO.glob("*/.espera-descarga")),
          "part": len(list(AUDIO.rglob("*.part"))), "zero": zero}
(OUT / "ib3-verify.json").write_text(
    json.dumps({"targets": targets, "totals": totals}, indent=1))
print("TOTAL", json.dumps(totals))
print("IB3_DONE")
