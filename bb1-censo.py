#!/usr/bin/env python3
"""BB1 censo VoiceBox solo Kaggle: patron censo-ay1.py.
Cuota GPU/TPU x7 cuentas + status kernels W y X (8/cuenta) + kmap solo lectura.
Concurrencia baja 10 desde el inicio (egress degradado en AH2), rondas de retry
solo ante ERROR (no 404), guardado incremental en bb1-censo.json.
Token solo en memoria desde ~/.kaggle/testing-accounts.json, nunca impreso.
Solo lectura: no push, no cancelar, cero locales, kmap intacto."""
import json, time, concurrent.futures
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
JSONP = DEST / "bb1-censo.json"
accounts = json.load(open(Path.home() / ".kaggle/testing-accounts.json"))

def estado(r):
    if not r or not r.get("ok"):
        return "ERROR_404" if r and "404" in r.get("error", "") else "ERROR"
    return (r.get("data") or {}).get("status", "QUEUED")

t0 = time.time()
doc = {"censo": "bb1-voicebox-solo-kaggle",
       "base": "censo-ay1.py (concurrencia 10)",
       "ts_utc": datetime.now(timezone.utc).isoformat(),
       "duracion_s": None,
       "nota": "data {} = QUEUED (enum omitido por SDK); ERROR_404 = kernel aun no pusheado (cap); kmap solo lectura, no tocado; sin push ni cancelaciones; cero locales",
       "resumen_conteo": {},
       "cuentas": [{"cuenta": u, "quota": None, "kernels_w": {s: None for s in W},
                    "kernels_x": {s: None for s in X}, "kmap_solo_lectura": None}
                   for u in USERS]}

# Reanudacion tras reinicio runtime 02:04 MST: cargar parcial incremental si existe
if JSONP.exists():
    try:
        _prev=json.load(open(JSONP))
        if _prev.get("censo")=="bb1-voicebox-solo-kaggle" and len(_prev.get("cuentas",[]))==7:
            doc=_prev; doc["nota"]+="; REANUDADO desde parcial incremental"
            print("REANUDADO desde parcial", doc.get("resumen_conteo"), flush=True)
    except Exception as e:
        print("REANUDADO_ERROR", type(e).__name__, flush=True)

def targets():
    t = []
    for i, c in enumerate(doc["cuentas"]):
        if not c["quota"] or not c["quota"].get("ok"): t.append((i, "quota", "__quota__"))
        for clave in ("kernels_w", "kernels_x"):
            for slug, r in c[clave].items():
                if estado(r) == "ERROR": t.append((i, clave, slug))
        if estado(c["kmap_solo_lectura"]) == "ERROR": t.append((i, "kmap", "kmap-gateway-qwen2-5-0-5b"))
    return t

def guardar():
    def conteo(clave): return dict(Counter(estado(r) for c in doc["cuentas"] for r in c[clave].values()))
    res = {"w": conteo("kernels_w"), "x": conteo("kernels_x")}
    res["w_mas_x"] = dict(Counter(res["w"]) + Counter(res["x"]))
    res["kmap_solo_lectura"] = dict(Counter(estado(c["kmap_solo_lectura"]) for c in doc["cuentas"]))
    res["quota_ok"] = sum(1 for c in doc["cuentas"] if c["quota"] and c["quota"].get("ok"))
    doc["resumen_conteo"] = res
    doc["duracion_s"] = round(time.time() - t0, 1)
    JSONP.write_text(json.dumps(doc, indent=2, ensure_ascii=False, default=str))
    return res

def one(t):
    i, clave, slug = t; u = USERS[i]
    cli = KernelsApiClient(KaggleHttpClient(api_token=accounts[i]["kgat"])); ts = time.time()
    try:
        if slug == "__quota__":
            r = cli.get_accelerator_quota_statistics(ApiGetAcceleratorQuotaStatisticsRequest())
        else:
            req = ApiGetKernelSessionStatusRequest(); req.user_name = u; req.kernel_slug = slug
            r = cli.get_kernel_session_status(req)
        d = r.to_dict() if hasattr(r, "to_dict") else str(r)
        out = {"ok": True, "s": round(time.time()-ts, 1), "intentos": 1, "data": d}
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
        out = {"ok": False, "s": round(time.time()-ts, 1), "intentos": 1, "error": err}
        print(u, slug, estado(out), err[:160], out["s"], "s", flush=True)
        return t, out

for ronda in range(1, 3):  # BB1: 1 retry ERROR (kmap persistente AT)
    tg = targets(); print(f"RONDA {ronda} targets={len(tg)} elapsed={round(time.time()-t0,1)}s", flush=True)
    if not tg: break
    with concurrent.futures.ThreadPoolExecutor(10) as ex:
        for (i, clave, slug), r in ex.map(one, tg):
            # guardar resultado si ok/404; si ERROR dejar para reintento pero registrar ultimo intento
            if clave == "quota": doc["cuentas"][i]["quota"] = r
            elif clave == "kmap": doc["cuentas"][i]["kmap_solo_lectura"] = r
            else: doc["cuentas"][i][clave][slug] = r
            guardar()
    res = guardar(); print("RESUMEN_RONDA", ronda, json.dumps(res), "restantes", len(targets()), flush=True)
    if targets(): time.sleep(10)

print("RESUMEN_ACTUALIZADO", json.dumps(guardar()), flush=True)
for c in doc["cuentas"]:
    q = (c["quota"].get("data") or {}) if c["quota"] and c["quota"].get("ok") else {}
    print("CUOTA", c["cuenta"], "GPU", (q.get("gpuQuota") or {}).get("timeUsed"), "/", (q.get("gpuQuota") or {}).get("totalTimeAllowed"), "reserved", (q.get("gpuQuota") or {}).get("timeReserved"), "TPU", (q.get("tpuQuota") or {}).get("timeUsed"), "/", (q.get("tpuQuota") or {}).get("totalTimeAllowed"), "reserved", (q.get("tpuQuota") or {}).get("timeReserved"), "refresh", q.get("quotaRefreshTime"), flush=True)
    print("TABLA", c["cuenta"], "W", ",".join(f"{s.replace('voicebox-','')}={estado(r)}" for s, r in c["kernels_w"].items()), "X", ",".join(f"{s.replace('voicebox-','')}={estado(r)}" for s, r in c["kernels_x"].items()), "kmap", estado(c["kmap_solo_lectura"]), flush=True)

# Diff vs censo-ay1.json (previo) (slug por slug + kmap + cuota)
try:
    prev=json.load(open(DEST/"censo-ay1.json"))
    cambios=[]
    for c,pc in zip(doc["cuentas"],prev["cuentas"]):
        for clave in ("kernels_w","kernels_x"):
            for slug,r in c[clave].items():
                a,b=estado(pc[clave][slug]),estado(r)
                if a!=b: cambios.append((c["cuenta"],slug,a,b))
        a,b=estado(pc["kmap_solo_lectura"]),estado(c["kmap_solo_lectura"])
        if a!=b: cambios.append((c["cuenta"],"kmap-gateway-qwen2-5-0-5b",a,b))
        def qsig(q):
            d=(q.get("data") or {}) if q and q.get("ok") else {}
            return ((d.get("gpuQuota") or {}).get("timeUsed"),(d.get("gpuQuota") or {}).get("timeReserved"),(d.get("tpuQuota") or {}).get("timeUsed"),(d.get("tpuQuota") or {}).get("timeReserved"),d.get("quotaRefreshTime"))
        if qsig(pc["quota"])!=qsig(c["quota"]): cambios.append((c["cuenta"],"__quota__",str(qsig(pc["quota"])),str(qsig(c["quota"]))))
    doc["diff_vs_censo_ay1"]=cambios; guardar()
    print("DIFF_VS_AY1",json.dumps(cambios),flush=True)
except Exception as e:
    print("DIFF_VS_AY1_ERROR",type(e).__name__,str(e)[:200],flush=True)
print("CENSO_BB1_DONE", doc["duracion_s"], "s restantes", len(targets()), "->", JSONP, flush=True)
