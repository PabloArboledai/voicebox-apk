#!/usr/bin/env python3
"""EH1 censo VoiceBox SOLO KAGGLE, solo lectura. Adaptado de eg1-censo.py.
7 cuentas testing (idx0-6 ~/.kaggle/testing-accounts.json, kgat en memoria):
  status voicebox-w-*/x-* (8/cuenta) + kmap solo lectura + cuota GPU/TPU.
Principal fernandocarrerar (~/.kaggle/kaggle.json, clasica username+key en
memoria): status voicebox-y-{cpu,cpu2,gpu,tpu} + cuota. Cuota total 8 cuentas.
Credenciales por ruta, valores nunca impresos (errores saneados).
Sin push/cancel/descarga, kmap nunca tocado/cancelado (solo status),
cero computo locales Rubén, nada en /tmp, cero audios no-Kaggle.
ERROR devuelto por la API (ok=True, p.ej. kmap) es estado legitimo: no se
reintenta (cm1 lo reintentaba en ronda 2). Solo se reintentan excepciones."""
import concurrent.futures, json, os, time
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
Y = ["voicebox-y-cpu", "voicebox-y-cpu2", "voicebox-y-gpu", "voicebox-y-tpu"]
KMAP = "kmap-gateway-qwen2-5-0-5b"
DEST = Path.home() / "workspace/voicebox-apk"
JSONP = DEST / "eh1-censo.json"
accounts = json.load(open(Path.home() / ".kaggle/testing-accounts.json"))
kj = json.load(open(Path.home() / ".kaggle/kaggle.json"))
PRINCIPAL = kj["username"]  # fernandocarrerar
SECRETS = [accounts[i]["kgat"] for i in range(7)] + [kj.get("key", "")]

def scrub(s):
    s = str(s)
    for v in SECRETS:
        if v and v in s:
            s = s.replace(v, "<redacted>")
    return s[:600]

def estado(r):
    if not r or not r.get("ok"):
        return "ERROR_404" if r and "404" in r.get("error", "") else "ERROR_EXC"
    return (r.get("data") or {}).get("status", "QUEUED")

def wav_count():
    d = DEST / "audios/continuo-kaggle"
    return sum(1 for _ in d.rglob("*.wav")) if d.exists() else None

t0 = time.time()
doc = {"censo": "eh1-voicebox-solo-kaggle",
       "ts_utc": datetime.now(timezone.utc).isoformat(), "duracion_s": None,
       "baseline_eg": "EG/EF: EG1 parcial 10/75 egress, EF completo; wav894 X15R+13Q+0C W21C+7Q Y fernandocarrerar cpu/cpu2/tpu COMPLETE+gpu QUEUED kmap 7ERROR solo lectura intacto cuota GPU 0s/21600 TPU 0s/72000 8/8 refresh 2026-12-19",
       "nota": "data {} = QUEUED; kmap solo lectura status, nunca tocar/cancelar; "
               "sin push/cancel/descarga; cero locales; credenciales por ruta",
       "wav_continuo_kaggle": wav_count(),
       "resumen_conteo": {},
       "cuentas": [{"cuenta": u, "quota": None,
                    "kernels_w": {s: None for s in W},
                    "kernels_x": {s: None for s in X},
                    "kmap_solo_lectura": None} for u in USERS],
       "principal": {"cuenta": PRINCIPAL, "quota": None,
                     "kernels_y": {s: None for s in Y}}}

# Resume solo si EH1_RESUME=1 (reutiliza ok=True, rehace faltantes/excepciones)
if os.environ.get("EH1_RESUME") == "1" and JSONP.exists():
    try:
        _prev = json.load(open(JSONP))
        if [c["cuenta"] for c in _prev["cuentas"]] == USERS:
            doc = _prev; doc["resume_ts_utc"] = datetime.now(timezone.utc).isoformat()
            print("RESUME desde eh1-censo.json", flush=True)
    except Exception as e:
        print("RESUME_ERROR", type(e).__name__, flush=True)

def falta(r):
    return not r or not r.get("ok")

def targets():
    t = []
    for i, c in enumerate(doc["cuentas"]):
        if falta(c["quota"]): t.append((i, "quota", "__quota__"))
        for clave in ("kernels_w", "kernels_x"):
            for slug, r in c[clave].items():
                if falta(r): t.append((i, clave, slug))
        if falta(c["kmap_solo_lectura"]): t.append((i, "kmap", KMAP))
    p = doc["principal"]
    if falta(p["quota"]): t.append((-1, "quota", "__quota__"))
    for slug, r in p["kernels_y"].items():
        if falta(r): t.append((-1, "kernels_y", slug))
    return t

def guardar():
    def conteo(clave):
        return dict(Counter(estado(r) for c in doc["cuentas"] for r in c[clave].values()))
    res = {"w": conteo("kernels_w"), "x": conteo("kernels_x")}
    res["w_mas_x"] = dict(Counter(res["w"]) + Counter(res["x"]))
    res["y_fernandocarrerar"] = dict(Counter(
        estado(r) for r in doc["principal"]["kernels_y"].values()))
    res["kmap_solo_lectura"] = dict(Counter(
        estado(c["kmap_solo_lectura"]) for c in doc["cuentas"]))
    res["quota_ok"] = (sum(1 for c in doc["cuentas"]
                           if c["quota"] and c["quota"].get("ok"))
                       + (1 if doc["principal"]["quota"]
                          and doc["principal"]["quota"].get("ok") else 0))
    res["quota_total_cuentas"] = 8
    doc["resumen_conteo"] = res
    doc["duracion_s"] = round(time.time() - t0, 1)
    JSONP.write_text(json.dumps(doc, indent=2, ensure_ascii=False, default=str))
    return res

def cliente(i):
    if i == -1:
        return KernelsApiClient(KaggleHttpClient(
            username=kj["username"], password=kj["key"]))
    return KernelsApiClient(KaggleHttpClient(api_token=accounts[i]["kgat"]))

def one(t):
    i, clave, slug = t
    u = PRINCIPAL if i == -1 else USERS[i]
    ts = time.time()
    try:
        cli = cliente(i)
        if slug == "__quota__":
            r = cli.get_accelerator_quota_statistics(
                ApiGetAcceleratorQuotaStatisticsRequest())
        else:
            req = ApiGetKernelSessionStatusRequest()
            req.user_name = u; req.kernel_slug = slug
            r = cli.get_kernel_session_status(req)
        d = r.to_dict() if hasattr(r, "to_dict") else str(r)
        out = {"ok": True, "s": round(time.time() - ts, 1), "data": d}
        detalle = estado(out)
        if slug == "__quota__":
            q = d or {}
            detalle = (f"QUOTA_OK GPU used={(q.get('gpuQuota') or {}).get('timeUsed')} "
                       f"reserved={(q.get('gpuQuota') or {}).get('timeReserved')} "
                       f"total={(q.get('gpuQuota') or {}).get('totalTimeAllowed')} "
                       f"TPU used={(q.get('tpuQuota') or {}).get('timeUsed')} "
                       f"reserved={(q.get('tpuQuota') or {}).get('timeReserved')} "
                       f"total={(q.get('tpuQuota') or {}).get('totalTimeAllowed')} "
                       f"refresh={q.get('quotaRefreshTime')}")
        print(u, slug, detalle, out["s"], "s", flush=True)
        return t, out
    except Exception as e:
        err = scrub(f"{type(e).__name__}: {e}")
        out = {"ok": False, "s": round(time.time() - ts, 1), "error": err}
        print(u, slug, estado(out), err[:160], out["s"], "s", flush=True)
        return t, out

for ronda in range(1, 3):
    tg = targets()
    print(f"RONDA {ronda} targets={len(tg)} elapsed={round(time.time()-t0,1)}s",
          flush=True)
    if not tg:
        break
    with concurrent.futures.ThreadPoolExecutor(10) as ex:
        for (i, clave, slug), r in ex.map(one, tg):
            if i == -1:
                if clave == "quota":
                    doc["principal"]["quota"] = r
                else:
                    doc["principal"]["kernels_y"][slug] = r
            elif clave == "quota":
                doc["cuentas"][i]["quota"] = r
            elif clave == "kmap":
                doc["cuentas"][i]["kmap_solo_lectura"] = r
            else:
                doc["cuentas"][i][clave][slug] = r
            guardar()
    print("RESUMEN_RONDA", ronda, json.dumps(guardar()),
          "restantes_exc", len(targets()), flush=True)
    if targets():
        time.sleep(10)

print("RESUMEN_ACTUALIZADO", json.dumps(guardar()), flush=True)
todas = doc["cuentas"] + [doc["principal"]]
for c in todas:
    q = (c["quota"].get("data") or {}) if c["quota"] and c["quota"].get("ok") else {}
    print("CUOTA", c["cuenta"], "GPU", (q.get("gpuQuota") or {}).get("timeUsed"), "/",
          (q.get("gpuQuota") or {}).get("totalTimeAllowed"), "reserved",
          (q.get("gpuQuota") or {}).get("timeReserved"), "TPU",
          (q.get("tpuQuota") or {}).get("timeUsed"), "/",
          (q.get("tpuQuota") or {}).get("totalTimeAllowed"), "reserved",
          (q.get("tpuQuota") or {}).get("timeReserved"),
          "refresh", q.get("quotaRefreshTime"), flush=True)
for c in doc["cuentas"]:
    print("TABLA", c["cuenta"], "W",
          ",".join(f"{s.replace('voicebox-','')}={estado(r)}"
                   for s, r in c["kernels_w"].items()),
          "X", ",".join(f"{s.replace('voicebox-','')}={estado(r)}"
                        for s, r in c["kernels_x"].items()),
          "kmap", estado(c["kmap_solo_lectura"]), flush=True)
print("TABLA", PRINCIPAL, "Y",
      ",".join(f"{s.replace('voicebox-','')}={estado(r)}"
               for s, r in doc["principal"]["kernels_y"].items()), flush=True)
print("WAV", doc["wav_continuo_kaggle"], flush=True)

# Diff vs EF1: W/X/kmap/Y/cuota vs ef1-censo.json (baseline EF)
try:
    cambios = []
    prev = json.load(open(DEST / "ef1-censo.json"))
    for c, pc in zip(doc["cuentas"], prev["cuentas"]):
        for clave in ("kernels_w", "kernels_x"):
            for slug, r in c[clave].items():
                a, b = estado(pc[clave][slug]), estado(r)
                if a != b:
                    cambios.append([c["cuenta"], slug, a, b])
        a, b = estado(pc["kmap_solo_lectura"]), estado(c["kmap_solo_lectura"])
        if a != b:
            cambios.append([c["cuenta"], KMAP, a, b])
    for slug, r in doc["principal"]["kernels_y"].items():
        a = estado(prev["principal"]["kernels_y"][slug]); b = estado(r)
        if a != b:
            cambios.append([PRINCIPAL, slug, a, b])
    doc["diff_vs_ef1"] = cambios
    prev_q = {}
    for e in prev["cuentas"] + [prev["principal"]]:
        if e["quota"] and e["quota"].get("ok"):
            prev_q[e["cuenta"]] = e["quota"].get("data") or {}
    qcambios = []
    for c in todas:
        q = (c["quota"].get("data") or {}) if c["quota"] and c["quota"].get("ok") else {}
        pq = prev_q.get(c["cuenta"], {})
        for k in ("gpuQuota", "tpuQuota"):
            for f in ("timeUsed", "timeReserved", "totalTimeAllowed"):
                a, b = (pq.get(k) or {}).get(f), (q.get(k) or {}).get(f)
                if a != b:
                    qcambios.append([c["cuenta"], k, f, a, b])
        if pq.get("quotaRefreshTime") != q.get("quotaRefreshTime"):
            qcambios.append([c["cuenta"], "quotaRefreshTime",
                             pq.get("quotaRefreshTime"), q.get("quotaRefreshTime")])
    doc["diff_cuota_vs_ef1"] = qcambios
    doc["wav_diff_vs_ef1"] = (doc["wav_continuo_kaggle"] or 0) - (prev.get("wav_continuo_kaggle") or 0)
    guardar()
    print("DIFF_VS_EF1", json.dumps(cambios), flush=True)
    print("DIFF_CUOTA_VS_EF1", json.dumps(qcambios), flush=True)
    print("WAV_DIFF_VS_EF1", doc["wav_diff_vs_ef1"], flush=True)
except Exception as e:
    print("DIFF_VS_EF1_ERROR", type(e).__name__, scrub(str(e))[:200], flush=True)

# Diff vs EG1 solo targets ok en EG1 (parcial 10/75; ERROR_EXC no es cambio)
try:
    prevg = json.load(open(DEST / "eg1-censo.json"))
    cg, okg = [], 0
    for c, pc in zip(doc["cuentas"], prevg["cuentas"]):
        for clave in ("kernels_w", "kernels_x"):
            for slug, r in c[clave].items():
                if pc[clave][slug] and pc[clave][slug].get("ok"):
                    okg += 1
                    a, b = estado(pc[clave][slug]), estado(r)
                    if a != b: cg.append([c["cuenta"], slug, a, b])
        if pc["kmap_solo_lectura"] and pc["kmap_solo_lectura"].get("ok"):
            okg += 1
            a, b = estado(pc["kmap_solo_lectura"]), estado(c["kmap_solo_lectura"])
            if a != b: cg.append([c["cuenta"], KMAP, a, b])
        if pc["quota"] and pc["quota"].get("ok"): okg += 1
    for slug, r in doc["principal"]["kernels_y"].items():
        pr = prevg["principal"]["kernels_y"][slug]
        if pr and pr.get("ok"):
            okg += 1
            a, b = estado(pr), estado(r)
            if a != b: cg.append([PRINCIPAL, slug, a, b])
    if prevg["principal"]["quota"] and prevg["principal"]["quota"].get("ok"): okg += 1
    doc["diff_vs_eg1_ok"] = cg; doc["eg1_ok_targets"] = okg
    doc["wav_diff_vs_eg1"] = (doc["wav_continuo_kaggle"] or 0) - (prevg.get("wav_continuo_kaggle") or 0)
    guardar()
    print("DIFF_VS_EG1_OK", okg, json.dumps(cg), "WAV_DIFF", doc["wav_diff_vs_eg1"], flush=True)
except Exception as e:
    print("DIFF_VS_EG1_ERROR", type(e).__name__, scrub(str(e))[:200], flush=True)
print("CENSO_EH1_DONE", doc["duracion_s"], "s restantes_exc", len(targets()),
      "->", JSONP, flush=True)
