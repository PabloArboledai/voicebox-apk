#!/usr/bin/env python3
"""FJ4 status solo lectura 3 kernels X relanzados. Credenciales solo por ruta."""
import json, time, concurrent.futures
from pathlib import Path
from kagglesdk.kaggle_http_client import KaggleHttpClient
from kagglesdk.kernels.services.kernels_api_service import KernelsApiClient
from kagglesdk.kernels.types.kernels_api_service import ApiGetKernelSessionStatusRequest
USERS=["desintel","descargaintelectual","felipeoctavi0","eduardolicatero","miguelmartinez119","pabloalboreda","descargaintelectual7"]
accounts=json.load(open(Path.home()/".kaggle/testing-accounts.json"))
TARGETS=[("descargaintelectual","voicebox-x-cpu"),("felipeoctavi0","voicebox-x-tpu"),("pabloalboreda","voicebox-x-cpu2")]
def one(t):
 u,slug=t; t0=time.time()
 c=KernelsApiClient(KaggleHttpClient(api_token=accounts[USERS.index(u)]["kgat"]))
 req=ApiGetKernelSessionStatusRequest(); req.user_name=u; req.kernel_slug=slug
 d=c.get_kernel_session_status(req).to_dict()
 return {"cuenta":u,"slug":slug,"status":d.get("status") or "QUEUED","s":round(time.time()-t0,1)}
with concurrent.futures.ThreadPoolExecutor(3) as ex: out=list(ex.map(one,TARGETS))
for o in out: print(o)
Path("fj4-status3.json").write_text(json.dumps(out,indent=2))
print("FJ4_DONE")
