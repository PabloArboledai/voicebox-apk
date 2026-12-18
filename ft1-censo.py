#!/usr/bin/env python3
# FT census read-only: W/X per testing account, Y principal, kmap read-only, quota 8.
import concurrent.futures, json, time
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from kagglesdk.kaggle_http_client import KaggleHttpClient
from kagglesdk.kernels.services.kernels_api_service import KernelsApiClient
from kagglesdk.kernels.types.kernels_api_service import ApiGetAcceleratorQuotaStatisticsRequest, ApiGetKernelSessionStatusRequest
USERS=["desintel","descargaintelectual","felipeoctavi0","eduardolicatero","miguelmartinez119","pabloalboreda","descargaintelectual7"]
home=Path.home(); out=home/"workspace/voicebox-apk"
acc=json.load(open(home/".kaggle/testing-accounts.json")); kj=json.load(open(home/".kaggle/kaggle.json"))
def cli(i):
    return KernelsApiClient(KaggleHttpClient(username=kj["username"],password=kj["key"])) if i<0 else KernelsApiClient(KaggleHttpClient(api_token=acc[i]["kgat"]))
tasks=[]
for i,u in enumerate(USERS):
    tasks.append((i,u,"quota",""))
    for wave in "wx":
        for s in ("cpu","cpu2","gpu","tpu"): tasks.append((i,u,wave,f"voicebox-{wave}-{s}"))
    tasks.append((i,u,"kmap","kmap-gateway-qwen2-5-0-5b"))
tasks.append((-1,kj["username"],"quota",""))
for s in ("cpu","cpu2","gpu","tpu"): tasks.append((-1,kj["username"],"y",f"voicebox-y-{s}"))
def one(t):
    i,u,kind,slug=t; t0=time.time()
    try:
        c=cli(i)
        if kind=="quota": r=c.get_accelerator_quota_statistics(ApiGetAcceleratorQuotaStatisticsRequest())
        else:
            req=ApiGetKernelSessionStatusRequest(); req.user_name=u; req.kernel_slug=slug
            r=c.get_kernel_session_status(req)
        o={"ok":True,"s":round(time.time()-t0,1),"data":r.to_dict()}
    except Exception as e:
        o={"ok":False,"s":round(time.time()-t0,1),"error":type(e).__name__}
    st=(o.get("data") or {}).get("status","QUEUED") if o["ok"] and kind!="quota" else ("QUOTA_OK" if o["ok"] else "ERR")
    print(u,slug or "quota",st,o["s"],flush=True); return t,o
t0=time.time(); res={}
with concurrent.futures.ThreadPoolExecutor(25) as ex:
    for t,o in ex.map(one,tasks): res[t]=o
bad=[t for t,o in res.items() if not o["ok"]]
if bad:
    print("RETRY",len(bad),flush=True); time.sleep(5)
    with concurrent.futures.ThreadPoolExecutor(25) as ex:
        for t,o in ex.map(one,bad): res[t]=o
def st(o): return (o.get("data") or {}).get("status","QUEUED") if o["ok"] else "ERROR_EXC"
doc={"ts_utc":datetime.now(timezone.utc).isoformat(),"duracion_s":round(time.time()-t0,1),"targets":len(tasks),"ok":sum(o["ok"] for o in res.values()),"cuentas":[],"principal":{}}
for i,u in enumerate(USERS):
    doc["cuentas"].append({"cuenta":u,"quota":res[(i,u,"quota","")],
      "kernels_w":{f"voicebox-w-{s}":res[(i,u,"w",f"voicebox-w-{s}")] for s in ("cpu","cpu2","gpu","tpu")},
      "kernels_x":{f"voicebox-x-{s}":res[(i,u,"x",f"voicebox-x-{s}")] for s in ("cpu","cpu2","gpu","tpu")},
      "kmap_solo_lectura":res[(i,u,"kmap","kmap-gateway-qwen2-5-0-5b")]})
pu=kj["username"]
doc["principal"]={"cuenta":pu,"quota":res[(-1,pu,"quota","")],"kernels_y":{f"voicebox-y-{s}":res[(-1,pu,"y",f"voicebox-y-{s}")] for s in ("cpu","cpu2","gpu","tpu")}}
doc["resumen"]={k:dict(Counter(st(r) for c in doc["cuentas"] for r in c[f"kernels_{k}"].values())) for k in "wx"}
doc["resumen"]["y"]=dict(Counter(st(r) for r in doc["principal"]["kernels_y"].values()))
doc["resumen"]["kmap"]=dict(Counter(st(c["kmap_solo_lectura"]) for c in doc["cuentas"]))
doc["resumen"]["quota_ok"]=sum(c["quota"]["ok"] for c in doc["cuentas"]+[doc["principal"]])
base=out/"audios/continuo-kaggle"; w=list(base.rglob("*.wav"))
doc["wav"]={"count":len(w),"bytes":sum(p.stat().st_size for p in w),"riff":sum(1 for p in w if p.open('rb').read(4)==b'RIFF'),"markers":len(list(base.rglob(".descargado"))),"espera":sorted(p.parent.name for p in base.glob("*/.espera-descarga")),"part":len(list(base.rglob("*.part")))}
try:
    prev=json.load(open(out/"fs1-censo.json")); ch=[]
    for c,pc in zip(doc["cuentas"],prev["cuentas"]):
        for k in ("kernels_w","kernels_x"):
            for s,r in c[k].items():
                if st(pc[k][s])!=st(r): ch.append([c["cuenta"],s,st(pc[k][s]),st(r)])
        if st(pc["kmap_solo_lectura"])!=st(c["kmap_solo_lectura"]): ch.append([c["cuenta"],"kmap",st(pc["kmap_solo_lectura"]),st(c["kmap_solo_lectura"])])
    for s,r in doc["principal"]["kernels_y"].items():
        if st(prev["principal"]["kernels_y"][s])!=st(r): ch.append([pu,s,st(prev["principal"]["kernels_y"][s]),st(r)])
    doc["diff_vs_fs1"]=ch
except Exception as e: doc["diff_error"]=type(e).__name__
json.dump(doc,open(out/"ft1-censo.json","w"),indent=2,ensure_ascii=False)
print("RESUMEN",json.dumps(doc["resumen"])); print("WAV",json.dumps(doc["wav"])); print("DIFF",json.dumps(doc.get("diff_vs_fs1")))
for c in doc["cuentas"]+[doc["principal"]]:
    q=(c["quota"].get("data") or {}) if c["quota"]["ok"] else {}
    print("CUOTA",c["cuenta"],q.get("gpuQuota"),q.get("tpuQuota"),q.get("quotaRefreshTime"))
print("FT1_DONE",doc["duracion_s"],doc["ok"],"/",doc["targets"])
