#!/usr/bin/env python3
"""GA3 verificacion sha256 contra manifest-x.json del COMPLETE nuevo en ventana FZ
(descargaintelectual x-cpu DL 12:35 UTC, felipeoctavi0 x-tpu DL 12:47 UTC, pabloalboreda x-cpu2 DL 12:59 UTC, vigilante) + totales wav.
"""
import hashlib, json
from pathlib import Path

BASE = Path.home() / "workspace/voicebox-apk"
AUDIO = BASE / "audios/continuo-kaggle"
TARGETS = ["descargaintelectual-voicebox-x-cpu", "felipeoctavi0-voicebox-x-tpu", "pabloalboreda-voicebox-x-cpu2"]

results = {}
for name in TARGETS:
    d = AUDIO / name
    manifest = json.loads((d / "manifest-x.json").read_text())
    entries = manifest if isinstance(manifest, list) else manifest.get("jobs", manifest.get("files", manifest))
    ok = total = 0; bad = []
    items = entries.items() if isinstance(entries, dict) else (
        (e.get("file") or e.get("name") or e.get("path"), e) for e in entries)
    for fname, meta in items:
        if not fname:
            continue
        sha = meta.get("sha256") or meta.get("sha") if isinstance(meta, dict) else meta
        if not sha:
            continue
        total += 1
        if not Path(fname).suffix:
            fname = fname + ".wav"
        p = d / Path(fname).name
        if p.exists() and hashlib.sha256(p.read_bytes()).hexdigest() == sha:
            ok += 1
        else:
            bad.append(Path(fname).name)
    wav = len(list(d.glob("*.wav")))
    marker = (d / ".descargado").exists()
    print(name, ok, "/", total, "marker", marker, "wav", wav, "bad", bad)
    results[name] = {"sha_ok": ok, "sha_total": total, "marker": marker,
                     "wav": wav, "bad": bad}

wavs = sorted(AUDIO.glob("*/*.wav"))
riff = sum(1 for w in wavs if open(w, "rb").read(12)[8:12] == b"WAVE")
totals = {"wav": len(wavs), "bytes": sum(w.stat().st_size for w in wavs), "riff": riff,
          "markers": len(list(AUDIO.glob("*/.descargado"))),
          "espera": sorted(p.parent.name for p in AUDIO.glob("*/.espera-descarga")),
          "part": len(list(AUDIO.glob("*/*.part"))),
          "zero": sum(1 for w in wavs if w.stat().st_size == 0)}
print("TOTAL", json.dumps(totals))
(BASE / "ga3-verify.json").write_text(json.dumps({"targets": results, "totals": totals}, indent=1))
print("GA3_DONE")
