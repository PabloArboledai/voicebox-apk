#!/usr/bin/env python3
"""CM3 censo TOTAL Kaggle, solo lectura, cero locales Rubén.
Todas las cuentas distintas en almacenes VM: principal fernandocarrerar
(~/.kaggle/kaggle.json, clásica) + testing-accounts.json 13 entradas
(0-6 kgat, 7/11/12 clásica duplicados, 8-10 gmail solo password).
Sops/CREDENTIALS_DB/réplicas verificados aparte: sin cuentas extra.
Cuota GPU/TPU usada/reservada/total/refresh + uso actual (kernels propios
recientes, group=my) vía SDK, credencial transitoria en memoria, nunca
impresa. Sin push/cancel/descarga, no tocar kmap."""
import concurrent.futures, json, time
from datetime import datetime, timezone
from pathlib import Path
from kagglesdk.kaggle_http_client import KaggleHttpClient
from kagglesdk.kernels.services.kernels_api_service import KernelsApiClient
from kagglesdk.kernels.types.kernels_api_service import (
    ApiGetAcceleratorQuotaStatisticsRequest, ApiListKernelsRequest,
    KernelsListSortType, KernelsListViewType)

DEST = Path.home() / "workspace/voicebox-apk"
JSONP = DEST / "cm3-censo-total.json"
USERS7 = ["desintel", "descargaintelectual", "felipeoctavi0", "eduardolicatero",
          "miguelmartinez119", "pabloalboreda", "descargaintelectual7"]
ta = json.load(open(Path.home() / ".kaggle/testing-accounts.json"))
kj = json.load(open(Path.home() / ".kaggle/kaggle.json"))
SECRETS = [v for a in ta for v in a.values() if isinstance(v, str) and len(v) > 8] + [kj.get("key", "")]

def scrub(s):
    s = str(s)
    for v in SECRETS:
        if v and v in s:
            s = s.replace(v, "<redacted>")
    return s[:600]

# (etiqueta, cuenta_esperada, kwargs cliente, tipo)
ENTRADAS = [("principal", kj["username"], dict(username=kj["username"], password=kj["key"]), "clasica")]
for i, u in enumerate(USERS7):
    ENTRADAS.append((f"testing[{i}]", u, dict(api_token=ta[i]["kgat"]), "kgat"))
for i in (7, 11, 12):
    ENTRADAS.append((f"testing[{i}]", ta[i]["username"],
                     dict(username=ta[i]["username"], password=ta[i]["key"]), "clasica-duplicado"))
for i in (8, 9, 10):
    ENTRADAS.append((f"testing[{i}]", ta[i]["username"],
                     dict(username=ta[i]["username"], password=ta[i]["password"]), "gmail-password-sin-api"))

t0 = time.time()
doc = {"censo": "cm3-censo-total-kaggle",
       "ts_utc": datetime.now(timezone.utc).isoformat(), "duracion_s": None,
       "nota": "solo lectura; credenciales por ruta, valores nunca impresos; cero locales; kmap no tocado",
       "almacenes": {
           "~/.kaggle/kaggle.json": "principal fernandocarrerar",
           "~/.kaggle/testing-accounts.json": "13 entradas (0-6 kgat, 7/11/12 clasica duplicados, 8-10 gmail password)",
           "sops secrets.enc.yaml (monorepo/hotfix/llaves)": "kaggle_main + kaggle_testing 13, identicos al almacen vivo (igualdad verificada sin imprimir valores)",
           "mesh-vault CREDENTIALS_DB.json": "sin entradas kaggle",
           "replicas llaves/privado, .aws-migracion-replica, .rescate mat-test": "identicas al almacen vivo, sin cuentas extra",
           "skills kaggle-lab/kaggle-controls + CENSO-CUENTAS-I + LLAVES-KAGGLE-NODOS": "principal + 7 testing, sin cuentas extra"},
       "entradas": [{"etiqueta": e, "cuenta": u, "auth": tipo, "quota": None, "kernels_propios_recientes": None}
                    for e, u, _, tipo in ENTRADAS]}

def guardar():
    doc["duracion_s"] = round(time.time() - t0, 1)
    JSONP.write_text(json.dumps(doc, indent=2, ensure_ascii=False, default=str))

def quota_task(idx):
    e, u, kw, tipo = ENTRADAS[idx]; ts = time.time()
    try:
        cli = KernelsApiClient(KaggleHttpClient(**kw))
        r = cli.get_accelerator_quota_statistics(ApiGetAcceleratorQuotaStatisticsRequest())
        d = r.to_dict() if hasattr(r, "to_dict") else {}
        out = {"ok": True, "s": round(time.time() - ts, 1), "data": d}
        q = d or {}
        print(e, u, "QUOTA_OK GPU used", (q.get("gpuQuota") or {}).get("timeUsed"),
              "reserved", (q.get("gpuQuota") or {}).get("timeReserved"),
              "total", (q.get("gpuQuota") or {}).get("totalTimeAllowed"),
              "TPU used", (q.get("tpuQuota") or {}).get("timeUsed"),
              "reserved", (q.get("tpuQuota") or {}).get("timeReserved"),
              "total", (q.get("tpuQuota") or {}).get("totalTimeAllowed"),
              "refresh", q.get("quotaRefreshTime"), out["s"], "s", flush=True)
    except Exception as ex:
        out = {"ok": False, "s": round(time.time() - ts, 1), "error": scrub(f"{type(ex).__name__}: {ex}")}
        print(e, u, "QUOTA_ERROR", out["error"][:160], out["s"], "s", flush=True)
    return idx, "quota", out

def list_task(idx):
    e, u, kw, tipo = ENTRADAS[idx]; ts = time.time()
    try:
        cli = KernelsApiClient(KaggleHttpClient(**kw))
        req = ApiListKernelsRequest()
        req.group = KernelsListViewType.PROFILE; req.user = u; req.page_size = 10; req.sort_by = KernelsListSortType.DATE_RUN
        r = cli.list_kernels(req)
        d = r.to_dict() if hasattr(r, "to_dict") else {}
        kernels = d.get("kernels") or []
        slim = [{"ref": k.get("ref"), "title": k.get("title"),
                 "lastRunTime": k.get("lastRunTime"), "totalVotes": k.get("totalVotes")}
                for k in kernels if isinstance(k, dict)]
        out = {"ok": True, "s": round(time.time() - ts, 1), "n": len(slim), "kernels": slim}
        print(e, u, "LIST_OK n=", len(slim), [k["ref"] for k in slim[:3]], out["s"], "s", flush=True)
    except Exception as ex:
        out = {"ok": False, "s": round(time.time() - ts, 1), "error": scrub(f"{type(ex).__name__}: {ex}")}
        print(e, u, "LIST_ERROR", out["error"][:160], out["s"], "s", flush=True)
    return idx, "kernels_propios_recientes", out

# Resume: reutiliza quotas ya medidas, solo rehace list fallidos
if JSONP.exists():
    try:
        prev = json.load(open(JSONP))
        if [e["etiqueta"] for e in prev["entradas"]] == [e["etiqueta"] for e in doc["entradas"]]:
            for en, pe in zip(doc["entradas"], prev["entradas"]):
                if pe.get("quota"): en["quota"] = pe["quota"]
            doc["resume_ts_utc"] = datetime.now(timezone.utc).isoformat()
            print("RESUME quotas desde cm3-censo-total.json", flush=True)
    except Exception as e:
        print("RESUME_ERROR", type(e).__name__, flush=True)
guardar()
tasks = [(quota_task, i) for i in range(len(ENTRADAS)) if not doc["entradas"][i]["quota"]]
tasks += [(list_task, i) for i in range(8)
          if not (doc["entradas"][i]["kernels_propios_recientes"] or {}).get("ok")]
print(f"CM3_START tareas={len(tasks)} entradas={len(ENTRADAS)}", flush=True)
with concurrent.futures.ThreadPoolExecutor(11) as ex:
    futs = [ex.submit(fn, i) for fn, i in tasks]
    for f in concurrent.futures.as_completed(futs):
        idx, clave, out = f.result()
        doc["entradas"][idx][clave] = out
        guardar()
        print("AVANCE", sum(1 for en in doc["entradas"] if en["quota"]),
              "/", len(ENTRADAS), "quotas,", round(time.time() - t0, 1), "s", flush=True)

ok = sum(1 for en in doc["entradas"] if en["quota"] and en["quota"].get("ok"))
print(f"CENSO_CM3_DONE {doc['duracion_s']}s quota_ok={ok}/{len(ENTRADAS)} -> {JSONP}", flush=True)
