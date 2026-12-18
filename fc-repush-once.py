#!/usr/bin/env python3
"""FC repush una pasada X: relanza COMPLETE ya descargados (marker), skip RUNNING/QUEUED y COMPLETE sin marker <2h."""
import json,sys,time,concurrent.futures
from pathlib import Path
from kagglesdk.kaggle_http_client import KaggleHttpClient
from kagglesdk.kernels.services.kernels_api_service import KernelsApiClient
from kagglesdk.kernels.types.kernels_api_service import ApiGetKernelSessionStatusRequest, ApiSaveKernelRequest
USERS=["desintel","descargaintelectual","felipeoctavi0","eduardolicatero","miguelmartinez119","pabloalboreda","descargaintelectual7"]
ROOT=Path.home()/"workspace/voicebox-apk"; DEST=ROOT/"audios/continuo-kaggle"
accounts=json.load(open(Path.home()/".kaggle/testing-accounts.json"))
KINDS=sys.argv[1:] or ["w-cpu","w-tpu","w-cpu2","w-gpu"]
def client(idx): return KernelsApiClient(KaggleHttpClient(api_token=accounts[idx]["kgat"]))
def call(fn):
    t=time.time()
    try:
        r=fn(); return {"ok":True,"s":round(time.time()-t,1),"data":r.to_dict() if hasattr(r,"to_dict") else str(r)}
    except Exception as e: return {"ok":False,"s":round(time.time()-t,1),"error":f"{type(e).__name__}: {e}"[:600]}
def status(c,u,slug):
    req=ApiGetKernelSessionStatusRequest(); req.user_name=u; req.kernel_slug=slug
    return call(lambda:c.get_kernel_session_status(req))
def push_one(idx,kind):
    u=USERS[idx]; slug=f"voicebox-x-{kind[2:]}"; d=ROOT/"servicio/batch-x-kaggle"/kind/u
    meta=json.load(open(d/"kernel-metadata.json")); code=(d/meta["code_file"]).read_text()
    c=client(idx); st=status(c,u,slug)
    if st.get("data",{}).get("status") in ("RUNNING",) or (st["ok"] and st.get("data")=={}):
        print(u,slug,"SKIP queued/running",st,flush=True); return {"cuenta":u,"slug":slug,"accion":"skip","pre":st}
    dest=DEST/f"{u}-{slug}"
    if st.get("data",{}).get("status")=="COMPLETE" and not (dest/".descargado").exists():
        espera=dest/".espera-descarga"; dest.mkdir(parents=True,exist_ok=True)
        if not espera.exists(): espera.write_text(str(time.time()))
        if time.time()-float(espera.read_text())<7200:
            print(u,slug,"SKIP complete-sin-descargar (vigilante primero)",st,flush=True)
            return {"cuenta":u,"slug":slug,"accion":"skip-espera-descarga","pre":st}
        print(u,slug,"COMPLETE sin marker >2h: push igual",flush=True)
    req=ApiSaveKernelRequest(); req.slug=meta["id"]; req.new_title=meta["title"]; req.text=code
    req.language="python"; req.kernel_type="script"; req.is_private=True
    req.enable_gpu=meta.get("enable_gpu",False); req.enable_tpu=meta.get("enable_tpu",False); req.enable_internet=True
    if meta.get("machine_shape"): req.machine_shape=meta["machine_shape"]
    pr=call(lambda:c.save_kernel(req)); print(u,slug,"PUSH",pr,flush=True)
    if pr.get("ok"):
        dest.mkdir(parents=True,exist_ok=True)
        (dest/".descargado").unlink(missing_ok=True); (dest/".espera-descarga").unlink(missing_ok=True)
        (dest/".ultimo-push").write_text(str(time.time()))
    post=status(c,u,slug); print(u,slug,"POST",post,flush=True)
    return {"cuenta":u,"slug":slug,"accion":"push","pre":st,"push":pr,"post":post}
def per_account(idx): return [push_one(idx,k) for k in KINDS]
with concurrent.futures.ThreadPoolExecutor(7) as ex:
    out=[r for sub in ex.map(per_account,range(7)) for r in sub]
DEST.mkdir(parents=True,exist_ok=True); p=DEST/"push-x-sdk.json"
prev=json.loads(p.read_text()) if p.exists() else []
p.write_text(json.dumps(prev+out,indent=2,ensure_ascii=False,default=str)); print("PUSH_DONE",len(out))
