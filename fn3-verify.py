#!/usr/bin/env python3
# FN verify sha256 vs manifest-x.json for X COMPLETE downloaded in FN window + wav census.
import json,hashlib
from pathlib import Path
base=Path("audios/continuo-kaggle")
targets=["descargaintelectual-voicebox-x-cpu2","eduardolicatero-voicebox-x-cpu","descargaintelectual7-voicebox-x-tpu"]
out={}
for dname in targets:
    d=base/dname; m=json.load(open(d/"manifest-x.json")); ok=0; bad=[]
    for j in m["jobs"]:
        p=d/(j["name"]+".wav")
        h=hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else None
        riff=p.open('rb').read(4)==b'RIFF' if p.exists() else False
        if h==j["sha256"] and riff and p.stat().st_size==j["bytes"]: ok+=1
        else: bad.append(j["name"])
    out[dname]={"jobs":len(m["jobs"]),"sha_ok":ok,"bad":bad,"marker":(d/".descargado").exists(),"wav":len(list(d.glob("*.wav")))}
    print(dname,ok,"/",len(m["jobs"]),"marker",out[dname]["marker"],"wav",out[dname]["wav"],"bad",bad)
w=list(base.rglob("*.wav"))
out["total"]={"wav":len(w),"bytes":sum(p.stat().st_size for p in w),"riff":sum(1 for p in w if p.open('rb').read(4)==b'RIFF'),
 "markers":len(list(base.rglob(".descargado"))),"espera":sorted(p.parent.name for p in base.glob("*/.espera-descarga")),
 "part":len(list(base.rglob("*.part"))),"zero":sum(1 for p in w if p.stat().st_size==0)}
print("TOTAL",json.dumps(out["total"]))
json.dump(out,open("fn3-verify.json","w"),indent=2,ensure_ascii=False)
print("FN3_DONE")
