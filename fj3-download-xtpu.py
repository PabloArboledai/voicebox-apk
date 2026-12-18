#!/usr/bin/env python3
"""FJ3 descarga dirigida felipeoctavi0/voicebox-x-tpu COMPLETE (censo FJ1).
Motivo: destino con 18 wav de version anterior y sin marker; FJ2 haria SKIP anti-duplicado.
Staging + RIFF + sha256 manifest 12/12 antes de mover y escribir marker.
Credenciales solo por ruta. Solo Kaggle, cero locales."""
import hashlib, json, os, shutil, subprocess, time
from pathlib import Path
ROOT=Path.home()/"workspace/voicebox-apk"; DEST=ROOT/"audios/continuo-kaggle"
USER="felipeoctavi0"; SLUG="voicebox-x-tpu"
USERS=["desintel","descargaintelectual","felipeoctavi0","eduardolicatero","miguelmartinez119","pabloalboreda","descargaintelectual7"]
accounts=json.load(open(Path.home()/".kaggle/testing-accounts.json"))
def sha256(p):
    h=hashlib.sha256()
    with p.open("rb") as fh:
        for chunk in iter(lambda:fh.read(1<<20),b""): h.update(chunk)
    return h.hexdigest()
def riff_ok(p):
    h=p.open("rb").read(12); return h[:4]==b"RIFF" and h[8:12]==b"WAVE"
def counts():
    wav=list(DEST.rglob("*.wav"))
    return {"wav":len(wav),"bytes_wav":sum(p.stat().st_size for p in wav),
            "markers":len(list(DEST.rglob(".descargado"))),"part":len(list(DEST.rglob("*.part"))),
            "riff_wave":sum(1 for p in wav if riff_ok(p)),
            "espera_descarga":len(list(DEST.rglob(".espera-descarga")))}
def manifest_check(d):
    mf=d/"manifest-x.json"; ok=bad=0; bad_names=[]
    if mf.exists():
        data=json.loads(mf.read_text()); jobs=data.get("jobs") if isinstance(data,dict) else data
        for j in jobs or []:
            if isinstance(j,dict) and j.get("sha256"):
                n=j.get("name") or j.get("file"); n=n if n.endswith(".wav") else n+".wav"
                p=d/n
                if p.exists() and sha256(p)==j["sha256"]: ok+=1
                else: bad+=1; bad_names.append(n)
    return ok,bad,bad_names
final=DEST/f"{USER}-{SLUG}"; stage=ROOT/"fj3-staging"/f"{USER}-{SLUG}"
doc={"ts_inicio":time.strftime("%F %T"),"antes":counts(),
     "destino_sha_antes":manifest_check(final)[:2]}
print(time.strftime("%F %T"),"FJ3 ANTES",doc["antes"],"sha_destino",doc["destino_sha_antes"],flush=True)
env=dict(os.environ); env["KAGGLE_API_TOKEN"]=accounts[USERS.index(USER)]["kgat"]
env.pop("KAGGLE_USERNAME",None); env.pop("KAGGLE_KEY",None)
kaggle=str(Path.home()/".venv-kaggle/bin/kaggle")
for intento in (1,2,3):
    if stage.exists(): shutil.rmtree(stage)
    stage.mkdir(parents=True)
    t=time.time()
    r=subprocess.run([kaggle,"kernels","output",f"{USER}/{SLUG}","-p",str(stage),"--page-size","200"],
                     env=env,capture_output=True,text=True,timeout=3600)
    files=sorted(f for f in stage.iterdir() if f.is_file())
    wav=[f for f in files if f.name.endswith(".wav")]
    ok,bad,bad_names=manifest_check(stage)
    res={"intento":intento,"dl_rc":r.returncode,"dl_s":round(time.time()-t,1),
         "n_files":len(files),"n_wav":len(wav),"riff_wave":sum(1 for p in wav if riff_ok(p)),
         "bytes_wav":sum(p.stat().st_size for p in wav),
         "manifest_sha_ok":ok,"manifest_sha_bad":bad,"bad_names":bad_names,
         "dl_out_tail":(r.stdout+r.stderr).strip()[-300:]}
    doc.setdefault("intentos",[]).append(res)
    print(time.strftime("%F %T"),USER,SLUG,"DL",res,flush=True)
    if r.returncode==0 and len(wav)==18 and res["riff_wave"]==18 and ok>0 and bad==0:
        break
else:
    res=None
if res and res["dl_rc"]==0 and res["manifest_sha_bad"]==0 and res["manifest_sha_ok"]>0:
    final.mkdir(parents=True,exist_ok=True)
    for f in sorted(stage.iterdir()):
        if f.is_file(): shutil.move(str(f),str(final/f.name))
    ok,bad,bad_names=manifest_check(final)
    names=sorted(f.name for f in final.iterdir() if f.is_file())
    doc["final"]={"manifest_sha_ok":ok,"manifest_sha_bad":bad,"bad_names":bad_names,"files":names}
    if bad==0 and ok>0:
        (final/".descargado").write_text("\n".join(names))
        doc["accion"]="MOVIDO_Y_MARKER_ESCRITO_TRAS_RIFF_SHA256"
    else:
        doc["accion"]="SIN_MARKER_SHA_FINAL_NO_COINCIDE"
else:
    doc["accion"]="SIN_MARKER_DL_NO_VALIDA_STAGING_CONSERVADO"
doc["despues"]=counts(); doc["ts_fin"]=time.strftime("%F %T")
(ROOT/"fj3-download.json").write_text(json.dumps(doc,indent=2,ensure_ascii=False))
print(time.strftime("%F %T"),"FJ3",doc["accion"],doc["despues"],flush=True)
print("FJ3_DONE",flush=True)
