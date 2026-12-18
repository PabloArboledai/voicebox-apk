#!/usr/bin/env python3
# FR puntual: estado post-repush/descarga de los X COMPLETE de la ventana FR.
import json
from pathlib import Path
from kagglesdk.kaggle_http_client import KaggleHttpClient
from kagglesdk.kernels.services.kernels_api_service import KernelsApiClient
from kagglesdk.kernels.types.kernels_api_service import ApiGetKernelSessionStatusRequest
home=Path.home(); acc=json.load(open(home/".kaggle/testing-accounts.json"))
USERS=["desintel","descargaintelectual","felipeoctavi0","eduardolicatero","miguelmartinez119","pabloalboreda","descargaintelectual7"]
targets=[("descargaintelectual7","voicebox-x-cpu"),("desintel","voicebox-x-cpu"),("miguelmartinez119","voicebox-x-cpu")]
out={}
for u,slug in targets:
    c=KernelsApiClient(KaggleHttpClient(api_token=acc[USERS.index(u)]["kgat"]))
    req=ApiGetKernelSessionStatusRequest(); req.user_name=u; req.kernel_slug=slug
    r=c.get_kernel_session_status(req).to_dict(); out[f"{u}/{slug}"]=r
    print(u,slug,r.get("status","QUEUED"))
json.dump(out,open("fr4-status.json","w"),indent=2,ensure_ascii=False)
print("FR4_DONE")
