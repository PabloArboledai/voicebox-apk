#!/usr/bin/env python3
"""JS push docs JS (parent 869e635) por API GitHub (gh api, token nunca impreso). Parent verificado, recibo ls-remote."""
import json, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path
OUT=Path(__file__).resolve().parent; REPO="PabloArboledai/voicebox-apk"
FILES=["ESTADO-JS.md","js0-probe.py","js0-probe.log","js0-probe.json",
 "js1-censo.py","js1-censo.log","js1-censo.json","js2-download.py","js2-download.log","js2-download.json",
 "js3-verify.py","js3-verify.log","js3-verify.json","js4-status.py","js4-status.log","js4-status.json",
 "js-lsremote.txt","js-lsremote.err","js-loops.txt","js-loops-ps.txt","js-push-docs.py"]
def gh(method,ep,payload=None):
    cmd=["gh","api","-X",method,ep]; stdin=None
    if payload is not None: cmd+=["--input","-"]; stdin=json.dumps(payload)
    p=subprocess.run(cmd,input=stdin,capture_output=True,text=True,timeout=300)
    if p.returncode!=0:
        print(f"gh api {method} {ep} rc={p.returncode}"); print(p.stderr[-1000:]); sys.exit(1)
    return json.loads(p.stdout) if p.stdout.strip() else {}
parent=(OUT/"js-lsremote.txt").read_text().split()[0]; print("parent",parent,flush=True)
current=gh("GET",f"repos/{REPO}/git/ref/heads/main")["object"]["sha"]
if current!=parent: print(f"ABORT ref {current} != parent {parent}"); sys.exit(2)
base_tree=gh("GET",f"repos/{REPO}/git/commits/{parent}")["tree"]["sha"]
entries=[]
for n in FILES:
    c=(OUT/n).read_text(); entries.append({"path":n,"mode":"100644","type":"blob","content":c})
    print("inline",n,len(c.encode()),flush=True)
tree=gh("POST",f"repos/{REPO}/git/trees",{"base_tree":base_tree,"tree":entries})
now=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
ident={"name":"PabloArboledai","email":"wad-saga-constrain@duck.com","date":now}
msg=("ESTADO-JS voicebox solo kaggle: 894 wav, X19R+8Q+1C sha12/12x4, cuota 0 8/8, "
     "API kaggle kernels.get denied probe JS0 85.2s, loops 16074/16075 vivos sin duplicar, disco 96pct")
commit=gh("POST",f"repos/{REPO}/git/commits",{"message":msg,"tree":tree["sha"],"parents":[parent],"author":ident,"committer":ident})
sha=commit["sha"]; print("commit",sha,flush=True)
gh("PATCH",f"repos/{REPO}/git/refs/heads/main",{"sha":sha,"force":False}); print("ref_updated",sha,flush=True)
verified=gh("GET",f"repos/{REPO}/git/ref/heads/main")["object"]["sha"]; print("ref_verified",verified,flush=True)
remote=""
for i in range(3):
    p=subprocess.run(["git","ls-remote",f"https://github.com/{REPO}.git","refs/heads/main"],
                     capture_output=True,text=True,timeout=300,cwd=str(Path.home()))
    remote=p.stdout.split()[0] if p.stdout.split() else ""
    print(f"ref_verified_lsremote {remote} rc={p.returncode} intento={i}",flush=True)
    if remote==sha: break
if verified!=sha or remote!=sha: print("ABORT recibo no coincide"); sys.exit(3)
print("JS_PUSH_DONE",sha,flush=True)
