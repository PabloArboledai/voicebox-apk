#!/usr/bin/env python3
"""FI1 censo solo lectura Kaggle: W28+X28+Y4+kmap7+cuota8=75. Credenciales solo por ruta."""
import concurrent.futures, json, time
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from kagglesdk.kaggle_http_client import KaggleHttpClient
from kagglesdk.kernels.services.kernels_api_service import KernelsApiClient
from kagglesdk.kernels.types.kernels_api_service import ApiGetAcceleratorQuotaStatisticsRequest, ApiGetKernelSessionStatusRequest
USERS=["desintel","descargaintelectual","felipeoctavi0","eduardolicatero","miguelmartinez119","pabloalboreda","descargaintelectual7"]
W=[f"voicebox-w-{s}" for s in ("cpu","cpu2","gpu","tpu")]
X=[f"voicebox-x-{s}" for s in ("cpu","cpu2","gpu","tpu")]
Y=[f"voicebox-y-{s}" for s in ("cpu","cpu2","gpu","tpu")]
KMAP="kmap-gateway-qwen2-5-0-5b"
home=Path.home(); outdir=home/"workspace/voicebox-apk"
accounts=json.load(open(home/".kaggle/testing-accounts.json")); kj=json.load(open(home/".kaggle/kaggle.json"))
secrets=[a.get("kgat","") for a in accounts[:7]]+[kj.get("key","")]
def scrub(s):
 for v in secrets:
  if v: s=str(s).replace(v,"<redacted>")
 return str(s)[:500]
def client(i):
 if i<0: return KernelsApiClient(KaggleHttpClient(username=kj["username"],password=kj["key"]))
 return KernelsApiClient(KaggleHttpClient(api_token=accounts[i]["kgat"]))
def estado(r):
 if not r or not r.get("ok"): return "ERROR_EXC"
 return (r.get("data") or {}).get("status","QUEUED")
tasks=[]
for i,u in enumerate(USERS):
 tasks.append((i,u,"quota","__quota__"))
 for s in W: tasks.append((i,u,"w",s))
 for s in X: tasks.append((i,u,"x",s))
 tasks.append((i,u,"kmap",KMAP))
tasks.append((-1,kj["username"],"quota","__quota__"))
for s in Y: tasks.append((-1,kj["username"],"y",s))
def one(t):
 i,u,clave,slug=t; t0=time.time()
 try:
  c=client(i)
  if slug=="__quota__": r=c.get_accelerator_quota_statistics(ApiGetAcceleratorQuotaStatisticsRequest())
  else:
   req=ApiGetKernelSessionStatusRequest(); req.user_name=u; req.kernel_slug=slug; r=c.get_kernel_session_status(req)
  o={"ok":True,"s":round(time.time()-t0,1),"data":r.to_dict() if hasattr(r,"to_dict") else str(r)}
 except Exception as e:
  o={"ok":False,"s":round(time.time()-t0,1),"error":scrub(f"{type(e).__name__}: {e}")}
 print(u,slug,estado(o) if slug!="__quota__" else ("QUOTA_OK" if o["ok"] else "QUOTA_ERR"),o["s"],flush=True)
 return t,o
t0=time.time(); results={}
with concurrent.futures.ThreadPoolExecutor(25) as ex:
 for t,o in ex.map(one,tasks): results[t]=o
bad=[t for t,o in results.items() if not o["ok"]]
if bad:
 print("RETRY",len(bad),flush=True); time.sleep(5)
 with concurrent.futures.ThreadPoolExecutor(25) as ex:
  for t,o in ex.map(one,bad): results[t]=o
doc={"ts_utc":datetime.now(timezone.utc).isoformat(),"duracion_s":round(time.time()-t0,1),"targets":len(tasks),"ok":sum(1 for o in results.values() if o["ok"]),"cuentas":[],"principal":{}}
for i,u in enumerate(USERS):
 doc["cuentas"].append({"cuenta":u,"quota":results[(i,u,"quota","__quota__")],"kernels_w":{s:results[(i,u,"w",s)] for s in W},"kernels_x":{s:results[(i,u,"x",s)] for s in X},"kmap_solo_lectura":results[(i,u,"kmap",KMAP)]})
pu=kj["username"]; doc["principal"]={"cuenta":pu,"quota":results[(-1,pu,"quota","__quota__")],"kernels_y":{s:results[(-1,pu,"y",s)] for s in Y}}
def cnt(vals): return dict(Counter(vals))
doc["resumen"]={"w":cnt(estado(r) for c in doc["cuentas"] for r in c["kernels_w"].values()),"x":cnt(estado(r) for c in doc["cuentas"] for r in c["kernels_x"].values()),"y":cnt(estado(r) for r in doc["principal"]["kernels_y"].values()),"kmap":cnt(estado(c["kmap_solo_lectura"]) for c in doc["cuentas"]),"quota_ok":sum(1 for c in doc["cuentas"]+[doc["principal"]] if c["quota"]["ok"])}
base=home/"workspace/voicebox-apk/audios/continuo-kaggle"; wavs=list(base.rglob("*.wav"))
doc["wav"]={"count":len(wavs),"bytes":sum(p.stat().st_size for p in wavs),"riff":sum(1 for p in wavs if open(p,'rb').read(4)==b'RIFF'),"markers":len(list(base.rglob(".descargado"))),"espera":sorted(str(p.parent.name) for p in base.glob("*/.espera-descarga")),"part":len(list(base.rglob("*.part")))}
try:
 prev=json.load(open(outdir/"fh1-censo.json")); cambios=[]
 for c,pc in zip(doc["cuentas"],prev["cuentas"]):
  for clave in ("kernels_w","kernels_x"):
   for s,r in c[clave].items():
    a,b=estado(pc[clave][s]),estado(r)
    if a!=b: cambios.append([c["cuenta"],s,a,b])
  a,b=estado(pc["kmap_solo_lectura"]),estado(c["kmap_solo_lectura"])
  if a!=b: cambios.append([c["cuenta"],KMAP,a,b])
 for s,r in doc["principal"]["kernels_y"].items():
  a,b=estado(prev["principal"]["kernels_y"][s]),estado(r)
  if a!=b: cambios.append([pu,s,a,b])
 doc["diff_vs_fh1"]=cambios
except Exception as e: doc["diff_error"]=scrub(e)
json.dump(doc,open(outdir/"fi1-censo.json","w"),indent=2,ensure_ascii=False,default=str)
print("RESUMEN",json.dumps(doc["resumen"])); print("WAV",json.dumps(doc["wav"])); print("DIFF",json.dumps(doc.get("diff_vs_fh1")))
for c in doc["cuentas"]+[doc["principal"]]:
 q=(c["quota"].get("data") or {}) if c["quota"]["ok"] else {}
 print("CUOTA",c["cuenta"],(q.get("gpuQuota") or {}),(q.get("tpuQuota") or {}),q.get("quotaRefreshTime"))
print("FI1_DONE",doc["duracion_s"],doc["ok"],"/",doc["targets"])
