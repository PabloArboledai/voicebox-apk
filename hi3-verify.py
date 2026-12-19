#!/usr/bin/env python3
"""HI3 verificacion sha256 contra manifest-x.json de los COMPLETE nuevos en ventana GD verificada en GD/HH
(miguelmartinez119 x-cpu2 DL 14:45:08 UTC + descargaintelectual7 x-tpu DL 14:45:21 UTC CICLO 2 + descargaintelectual x-cpu2 DL 15:10:08 UTC CICLO 3 + desintel x-cpu DL 15:34:51 UTC CICLO 4) + totales wav.
"""
import hashlib, json
from pathlib import Path

BASE = Path.home() / "workspace/voicebox-apk"
AUDIO = BASE / "audios/continuo-kaggle"
TARGETS = ["miguelmartinez119-voicebox-x-cpu2", "descargaintelectual7-voicebox-x-tpu",
           "descargaintelectual-voicebox-x-cpu2", "desintel-voicebox-x-cpu"]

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
(BASE / "hi3-verify.json").write_text(json.dumps({"targets": results, "totals": totals}, indent=1))
print("HI3_DONE")
