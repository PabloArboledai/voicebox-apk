#!/usr/bin/env python3
# FV puntual: estado post-repush/descarga de el X COMPLETE de la ventana FV + relanzados FU.
import json
from pathlib import Path
from kagglesdk.kaggle_http_client import KaggleHttpClient
from kagglesdk.kernels.services.kernels_api_service import KernelsApiClient
from kagglesdk.kernels.types.kernels_api_service import ApiGetKernelSessionStatusRequest
home=Path.home(); acc=json.load(open(home/".kaggle/testing-accounts.json"))
USERS=["desintel","descargaintelectual","felipeoctavi0","eduardolicatero","miguelmartinez119","pabloalboreda","descargaintelectual7"]
targets=[("pabloalboreda","voicebox-x-tpu"),("felipeoctavi0","voicebox-x-cpu"),("desintel","voicebox-x-cpu2")]
out={}
for u,slug in targets:
    c=KernelsApiClient(KaggleHttpClient(api_token=acc[USERS.index(u)]["kgat"]))
    req=ApiGetKernelSessionStatusRequest(); req.user_name=u; req.kernel_slug=slug
    r=c.get_kernel_session_status(req).to_dict(); out[f"{u}/{slug}"]=r
    print(u,slug,r.get("status","QUEUED"))
json.dump(out,open("fv4-status.json","w"),indent=2,ensure_ascii=False)
print("FV4_DONE")
