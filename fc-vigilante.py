#!/usr/bin/env python3
"""FC vigilante: descarga outputs COMPLETE a continuo-kaggle cada 10 min x72. Solo Kaggle."""
import json,os,subprocess,time,concurrent.futures
from pathlib import Path
USERS=["desintel","descargaintelectual","felipeoctavi0","eduardolicatero","miguelmartinez119","pabloalboreda","descargaintelectual7"]
ROOT=Path.home()/"workspace/voicebox-apk"; DEST=ROOT/"audios/continuo-kaggle"
SLUGS=["voicebox-x-cpu","voicebox-x-tpu","voicebox-x-cpu2","voicebox-x-gpu","voicebox-w-cpu","voicebox-w-tpu","voicebox-w-cpu2","voicebox-w-gpu","voicebox-continuo-cpu","voicebox-batch-audios"]
accounts=json.load(open(Path.home()/".kaggle/testing-accounts.json"))
def run(idx,args,timeout=900):
    env=dict(os.environ); env["KAGGLE_API_TOKEN"]=accounts[idx]["kgat"]; env.pop("KAGGLE_USERNAME",None); env.pop("KAGGLE_KEY",None)
    t=time.time()
    try:
        r=subprocess.run([str(Path.home()/".venv-kaggle/bin/kaggle")]+args,env=env,capture_output=True,text=True,timeout=timeout)
        return r.returncode,round(time.time()-t,1),(r.stdout+r.stderr).strip()[-500:]
    except Exception as e: return -1,round(time.time()-t,1),f"{type(e).__name__} {e}"
def one(idx):
    u=USERS[idx]
    for slug in SLUGS:
        rc,s,out=run(idx,["kernels","status",f"{u}/{slug}"])
        print(time.strftime("%F %T"),u,slug,rc,s,out[-140:],flush=True)
        if "COMPLETE" in out:
            d=DEST/f"{u}-{slug}"; d.mkdir(parents=True,exist_ok=True)
            if (d/".descargado").exists(): continue
            rc,s,out=run(idx,["kernels","output",f"{u}/{slug}","-p",str(d)])
            files=sorted(f.name for f in d.iterdir() if f.is_file())
            print(time.strftime("%F %T"),u,slug,"DL",rc,s,files,out[-200:],flush=True)
            if rc==0 and files: (d/".descargado").write_text("\n".join(files))
for ciclo in range(72):
    print("CICLO",ciclo,time.strftime("%F %T"),flush=True)
    with concurrent.futures.ThreadPoolExecutor(7) as ex: list(ex.map(one,range(7)))
    time.sleep(600)
