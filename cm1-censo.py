#!/usr/bin/env python3
"""CM1 censo VoiceBox solo Kaggle, solo lectura.
7 cuentas: status voicebox-w-*/x-* (8/cuenta) + kmap solo lectura + cuota GPU/TPU.
Credenciales desde ~/.kaggle/testing-accounts.json (indices 0-6, orden de cuentas
de la tarea), token solo en memoria, nunca impreso. Sin push/cancel/descarga."""
import concurrent.futures, json, time
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from kagglesdk.kaggle_http_client import KaggleHttpClient
from kagglesdk.kernels.services.kernels_api_service import KernelsApiClient
from kagglesdk.kernels.types.kernels_api_service import (
    ApiGetAcceleratorQuotaStatisticsRequest, ApiGetKernelSessionStatusRequest)

USERS = ["desintel", "descargaintelectual", "felipeoctavi0", "eduardolicatero",
         "miguelmartinez119", "pabloalboreda", "descargaintelectual7"]
W = ["voicebox-w-cpu", "voicebox-w-cpu2", "voicebox-w-gpu", "voicebox-w-tpu"]
X = ["voicebox-x-cpu", "voicebox-x-cpu2", "voicebox-x-gpu", "voicebox-x-tpu"]
DEST = Path.home() / "workspace/voicebox-apk"
JSONP = DEST / "cm1-censo.json"
accounts = json.load(open(Path.home() / ".kaggle/testing-accounts.json"))

def estado(r):
    if not r or not r.get("ok"):
        return "ERROR_404" if r and "404" in r.get("error", "") else "ERROR"
    return (r.get("data") or {}).get("status", "QUEUED")

t0 = time.time()
doc = {"censo": "cm1-voicebox-solo-kaggle",
       "ts_utc": datetime.now(timezone.utc).isoformat(), "duracion_s": None,
       "nota": "data {} = QUEUED; kmap solo lectura; sin push/cancel/descarga; cero locales",
       "resumen_conteo": {},
       "cuentas": [{"cuenta": u, "quota": None,
                    "kernels_w": {s: None for s in W},
                    "kernels_x": {s: None for s in X},
                    "kmap_solo_lectura": None} for u in USERS]}

# Resume tras reinicio VM 13:32 MST: reutiliza lecturas intento1, solo faltantes/ERROR
if JSONP.exists():
    try:
        _prev=json.load(open(JSONP))
        if [c["cuenta"] for c in _prev["cuentas"]]==USERS:
            doc=_prev; doc["resume_ts_utc"]=datetime.now(timezone.utc).isoformat()
            print("RESUME desde cm1-censo.json intento1", flush=True)
    except Exception as e:
        print("RESUME_ERROR", type(e).__name__, flush=True)

def targets():
    t = []
    for i, c in enumerate(doc["cuentas"]):
        if not c["quota"] or not c["quota"].get("ok"): t.append((i, "quota", "__quota__"))
        for clave in ("kernels_w", "kernels_x"):
            for slug, r in c[clave].items():
                if estado(r) == "ERROR": t.append((i, clave, slug))
        if estado(c["kmap_solo_lectura"]) == "ERROR":
            t.append((i, "kmap", "kmap-gateway-qwen2-5-0-5b"))
    return t

def guardar():
    def conteo(clave):
        return dict(Counter(estado(r) for c in doc["cuentas"] for r in c[clave].values()))
    res = {"w": conteo("kernels_w"), "x": conteo("kernels_x")}
    res["w_mas_x"] = dict(Counter(res["w"]) + Counter(res["x"]))
    res["kmap_solo_lectura"] = dict(Counter(estado(c["kmap_solo_lectura"]) for c in doc["cuentas"]))
    res["quota_ok"] = sum(1 for c in doc["cuentas"] if c["quota"] and c["quota"].get("ok"))
    doc["resumen_conteo"] = res
    doc["duracion_s"] = round(time.time() - t0, 1)
    JSONP.write_text(json.dumps(doc, indent=2, ensure_ascii=False, default=str))
    return res

def one(t):
    i, clave, slug = t; u = USERS[i]; ts = time.time()
    cli = KernelsApiClient(KaggleHttpClient(api_token=accounts[i]["kgat"]))
    try:
        if slug == "__quota__":
            r = cli.get_accelerator_quota_statistics(ApiGetAcceleratorQuotaStatisticsRequest())
        else:
            req = ApiGetKernelSessionStatusRequest(); req.user_name = u; req.kernel_slug = slug
            r = cli.get_kernel_session_status(req)
        d = r.to_dict() if hasattr(r, "to_dict") else str(r)
        out = {"ok": True, "s": round(time.time() - ts, 1), "data": d}
        detalle = estado(out)
        if slug == "__quota__":
            q = d or {}
            detalle = (f"QUOTA_OK GPU used={(q.get('gpuQuota') or {}).get('timeUsed')} "
                       f"reserved={(q.get('gpuQuota') or {}).get('timeReserved')} "
                       f"TPU used={(q.get('tpuQuota') or {}).get('timeUsed')} "
                       f"reserved={(q.get('tpuQuota') or {}).get('timeReserved')} "
                       f"refresh={q.get('quotaRefreshTime')}")
        print(u, slug, detalle, out["s"], "s", flush=True)
        return t, out
    except Exception as e:
        err = f"{type(e).__name__}: {e}"[:600]
        out = {"ok": False, "s": round(time.time() - ts, 1), "error": err}
        print(u, slug, estado(out), err[:160], out["s"], "s", flush=True)
        return t, out

for ronda in range(1, 3):
    tg = targets()
    print(f"RONDA {ronda} targets={len(tg)} elapsed={round(time.time()-t0,1)}s", flush=True)
    if not tg: break
    with concurrent.futures.ThreadPoolExecutor(10) as ex:
        for (i, clave, slug), r in ex.map(one, tg):
            if clave == "quota": doc["cuentas"][i]["quota"] = r
            elif clave == "kmap": doc["cuentas"][i]["kmap_solo_lectura"] = r
            else: doc["cuentas"][i][clave][slug] = r
            guardar()
    print("RESUMEN_RONDA", ronda, json.dumps(guardar()), "restantes", len(targets()), flush=True)
    if targets(): time.sleep(10)

print("RESUMEN_ACTUALIZADO", json.dumps(guardar()), flush=True)
for c in doc["cuentas"]:
    q = (c["quota"].get("data") or {}) if c["quota"] and c["quota"].get("ok") else {}
    print("CUOTA", c["cuenta"], "GPU", (q.get("gpuQuota") or {}).get("timeUsed"), "/",
          (q.get("gpuQuota") or {}).get("totalTimeAllowed"), "reserved",
          (q.get("gpuQuota") or {}).get("timeReserved"), "TPU",
          (q.get("tpuQuota") or {}).get("timeUsed"), "/",
          (q.get("tpuQuota") or {}).get("totalTimeAllowed"), "reserved",
          (q.get("tpuQuota") or {}).get("timeReserved"), "refresh", q.get("quotaRefreshTime"), flush=True)
    print("TABLA", c["cuenta"], "W",
          ",".join(f"{s.replace('voicebox-','')}={estado(r)}" for s, r in c["kernels_w"].items()),
          "X", ",".join(f"{s.replace('voicebox-','')}={estado(r)}" for s, r in c["kernels_x"].items()),
          "kmap", estado(c["kmap_solo_lectura"]), flush=True)

try:
    prev = json.load(open(DEST / "cl1-censo.json")); cambios = []
    for c, pc in zip(doc["cuentas"], prev["cuentas"]):
        for clave in ("kernels_w", "kernels_x"):
            for slug, r in c[clave].items():
                a, b = estado(pc[clave][slug]), estado(r)
                if a != b: cambios.append((c["cuenta"], slug, a, b))
        a, b = estado(pc["kmap_solo_lectura"]), estado(c["kmap_solo_lectura"])
        if a != b: cambios.append((c["cuenta"], "kmap-gateway-qwen2-5-0-5b", a, b))
    doc["diff_vs_cl1"] = cambios; guardar()
    print("DIFF_VS_CL1", json.dumps(cambios), flush=True)
except Exception as e:
    print("DIFF_VS_CL1_ERROR", type(e).__name__, str(e)[:200], flush=True)
print("CENSO_CM1_DONE", doc["duracion_s"], "s restantes", len(targets()), "->", JSONP, flush=True)
