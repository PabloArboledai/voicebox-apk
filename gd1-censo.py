#!/usr/bin/env python3
"""GD censo VoiceBox solo Kaggle, SDK solo lectura. 75 targets:
7 testing x (cuota + W4 + X4 + kmap1) + principal (cuota + Y4).
Credenciales solo por ruta (~/.kaggle/), nunca valores en salida.
kmap solo lectura: nunca tocar/cancelar.
Uso: gd1-censo.py [indice_cuenta]  (sin arg: lanza 8 subprocesos en paralelo)
"""
import json, os, subprocess, sys, time
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

TESTING = ["desintel", "descargaintelectual", "felipeoctavi0", "eduardolicatero",
           "miguelmartinez119", "pabloalboreda", "descargaintelectual7"]
PRINCIPAL = "fernandocarrerar"
KMAP = "kmap-gateway-qwen2-5-0-5b"
BASE = Path.home() / "workspace/voicebox-apk"
AUDIO = BASE / "audios/continuo-kaggle"


def call(fn):
    t = time.time()
    try:
        return {"ok": True, "s": round(time.time() - t, 1), "data": fn()}
    except Exception as e:  # noqa: BLE001
        return {"ok": False, "s": round(time.time() - t, 1), "error": type(e).__name__}


def timed(fn):
    t = time.time()
    try:
        data = fn()
        if hasattr(data, "to_dict"):
            data = data.to_dict()
        if isinstance(data, str):
            try:
                data = json.loads(data)
            except Exception:
                data = {"raw": data[:200]}
        return {"ok": True, "s": round(time.time() - t, 1), "data": data}
    except Exception as e:  # noqa: BLE001
        return {"ok": False, "s": round(time.time() - t, 1), "error": type(e).__name__}


def one_account(idx):
    if idx < 7:
        user = TESTING[idx]
        accts = json.loads((Path.home() / ".kaggle/testing-accounts.json").read_text())
        os.environ.pop("KAGGLE_USERNAME", None); os.environ.pop("KAGGLE_KEY", None)
        os.environ["KAGGLE_API_TOKEN"] = accts[idx]["kgat"]
        waves = {"kernels_w": [f"voicebox-w-{v}" for v in ("cpu", "cpu2", "gpu", "tpu")],
                 "kernels_x": [f"voicebox-x-{v}" for v in ("cpu", "cpu2", "gpu", "tpu")]}
    else:
        user = PRINCIPAL
        cfg = json.loads((Path.home() / ".kaggle/kaggle.json").read_text())
        os.environ.pop("KAGGLE_API_TOKEN", None)
        os.environ["KAGGLE_USERNAME"] = cfg["username"]; os.environ["KAGGLE_KEY"] = cfg["key"]
        waves = {"kernels_y": [f"voicebox-y-{v}" for v in ("cpu", "cpu2", "gpu", "tpu")]}
    from kaggle.api.kaggle_api_extended import KaggleApi
    api = KaggleApi(); api.authenticate()
    out = {"cuenta": user, "quota": timed(api.quota_view)}
    for sec, slugs in waves.items():
        out[sec] = {s: timed(lambda s=s: api.kernels_status(f"{user}/{s}")) for s in slugs}
    if idx < 7:
        out["kmap_solo_lectura"] = timed(lambda: api.kernels_status(f"{user}/{KMAP}"))
    print(json.dumps(out))


def status(entry):
    if not entry.get("ok"):
        return "ERROR_CALL"
    return (entry.get("data") or {}).get("status") or "QUEUED"  # gpu en cola: data {}


def wav_stats():
    wavs = sorted(AUDIO.glob("*/*.wav"))
    riff = zero = 0; total = 0
    for w in wavs:
        sz = w.stat().st_size; total += sz; zero += sz == 0
        with open(w, "rb") as f:
            riff += f.read(12)[8:12] == b"WAVE"
    markers = len(list(AUDIO.glob("*/.descargado")))
    espera = sorted(str(p.parent.name) for p in AUDIO.glob("*/.espera-descarga"))
    part = len(list(AUDIO.glob("*/*.part")))
    return {"count": len(wavs), "bytes": total, "riff": riff, "markers": markers,
            "espera": espera, "part": part, "zero": zero}


def main():
    if len(sys.argv) > 1:
        one_account(int(sys.argv[1])); return
    t0 = time.time()
    procs = [subprocess.Popen([sys.executable, __file__, str(i)],
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
             for i in range(8)]
    cuentas, principal = [], None
    for i, p in enumerate(procs):
        try:
            out, err = p.communicate(timeout=900)
        except subprocess.TimeoutExpired:
            p.kill(); out, err = p.communicate()
            print(f"cuenta {i} TIMEOUT900 killed")
            # reintento unico secuencial de la cuenta colgada
            p2 = subprocess.Popen([sys.executable, __file__, str(i)],
                                  stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            try:
                out, err = p2.communicate(timeout=600)
            except subprocess.TimeoutExpired:
                p2.kill(); p2.communicate()
                print(f"cuenta {i} TIMEOUT600 reintento, sin datos")
                continue
            if p2.returncode != 0:
                print(f"cuenta {i} reintento rc={p2.returncode} err={err[-300:]}")
                continue
            rec = json.loads(out.strip().splitlines()[-1])
            if i < 7:
                cuentas.append(rec)
            else:
                principal = rec
            continue
        if p.returncode != 0:
            print(f"cuenta {i} rc={p.returncode} err={err[-300:]}")
            continue
        rec = json.loads(out.strip().splitlines()[-1])
        if i < 7:
            cuentas.append(rec)
        else:
            principal = rec
    resumen = {}
    for wave, sec in (("w", "kernels_w"), ("x", "kernels_x")):
        resumen[wave] = dict(Counter(status(c[sec][s]) for c in cuentas for s in c[sec]))
    resumen["y"] = dict(Counter(status(principal["kernels_y"][s]) for s in principal["kernels_y"]))
    resumen["kmap"] = dict(Counter(status(c["kmap_solo_lectura"]) for c in cuentas))
    resumen["quota_ok"] = sum(c["quota"]["ok"] for c in cuentas) + bool(principal["quota"]["ok"])
    targets = sum(1 + sum(len(c[s]) for s in c if s.startswith("kernels_")) + 1 for c in cuentas) \
        + 1 + len(principal["kernels_y"])
    ok = sum(c["quota"]["ok"] + sum(e["ok"] for s in c if s.startswith("kernels_")
             for e in c[s].values()) + c["kmap_solo_lectura"]["ok"] for c in cuentas) \
        + principal["quota"]["ok"] + sum(e["ok"] for e in principal["kernels_y"].values())
    # diff vs GA1
    diff = []
    prev_path = BASE / "gc1-censo.json"
    if prev_path.exists():
        prev = json.loads(prev_path.read_text())
        prev_map = {}
        for c in prev["cuentas"]:
            for sec in ("kernels_w", "kernels_x"):
                for s, e in c[sec].items():
                    prev_map[(c["cuenta"], s)] = status(e)
        for c in cuentas:
            for sec in ("kernels_w", "kernels_x"):
                for s, e in c[sec].items():
                    old, new = prev_map.get((c["cuenta"], s)), status(e)
                    if old != new:
                        diff.append(f"{c['cuenta']} {s} {old} -> {new}")
    result = {"ts_utc": datetime.now(timezone.utc).isoformat(),
              "duracion_s": round(time.time() - t0, 1), "targets": targets, "ok": ok,
              "cuentas": cuentas, "principal": principal, "resumen": resumen,
              "wav": wav_stats(), "diff_vs_gc1": diff}
    out_json = BASE / "gd1-censo.json"
    out_json.write_text(json.dumps(result, indent=1))
    print(f"GD1 ts={result['ts_utc']} dur={result['duracion_s']}s targets={targets} ok={ok}")
    print("RESUMEN", json.dumps(resumen))
    print("WAV", json.dumps(result["wav"]))
    print("DIFF_vs_gc1", json.dumps(diff))
    for c in cuentas + [principal]:
        q = (c["quota"].get("data") or {})
        print(c["cuenta"], "quota_ok", c["quota"]["ok"],
              "gpu_used", (q.get("gpuQuota") or {}).get("timeUsed"),
              "tpu_used", (q.get("tpuQuota") or {}).get("timeUsed"),
              "refresh", q.get("quotaRefreshTime"))
    print("GD1_DONE")


if __name__ == "__main__":
    main()
