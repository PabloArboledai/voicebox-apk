#!/usr/bin/env python3
# FR sweep: confirm no other X/Y COMPLETE pending download (marker/18wav = skip).
import json
from pathlib import Path
home=Path.home(); root=home/"workspace/voicebox-apk"; dest=root/"audios/continuo-kaggle"
censo=json.load(open(root/"fr1-censo.json"))
rows=[]
def check(user,slug,res):
    st=(res.get("data") or {}).get("status","QUEUED") if res["ok"] else "ERROR_EXC"
    d=dest/f"{user}-{slug}"
    rows.append({"cuenta":user,"slug":slug,"status":st,"marker":(d/".descargado").exists(),
                 "wav_destino":len(list(d.glob("*.wav"))) if d.exists() else 0,
                 "espera":(d/".espera-descarga").exists()})
for c in censo["cuentas"]:
    for slug,res in c["kernels_x"].items(): check(c["cuenta"],slug,res)
for slug,res in censo["principal"]["kernels_y"].items(): check(censo["principal"]["cuenta"],slug,res)
pend=[r for r in rows if r["status"]=="COMPLETE" and not r["marker"]]
doc={"candidatos":rows,"complete_sin_marker":pend,"total":len(rows)}
json.dump(doc,open(root/"fr2-download.json","w"),indent=2,ensure_ascii=False)
for r in rows: print(r["cuenta"],r["slug"],r["status"],"marker" if r["marker"] else "-","wav",r["wav_destino"],"espera" if r["espera"] else "-")
print("FR2_DONE candidatos",len(rows),"complete_sin_marker",len(pend))
