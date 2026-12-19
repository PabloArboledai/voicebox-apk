#!/usr/bin/env python3
"""JT push docs JT (parent b192c56) por API GitHub (gh api, token nunca impreso). Parent verificado, recibo ls-remote."""
import json, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path
OUT=Path(__file__).resolve().parent; REPO="PabloArboledai/voicebox-apk"
FILES=["ESTADO-JT.md","jt0-probe.py","jt0-probe.log","jt0-probe.json",
 "jt1-censo.py","jt1-censo.log","jt1-censo.json","jt2-download.py","jt2-download.log","jt2-download.json",
 "jt3-verify.py","jt3-verify.log","jt3-verify.json","jt4-status.py","jt4-status.log","jt4-status.json",
 "jt-lsremote.txt","jt-lsremote.err","jt-loops.txt","jt-loops-ps.txt","jt-push-docs.py"]
def gh(method,ep,payload=None):
    cmd=["gh","api","-X",method,ep]; stdin=None
    if payload is not None: cmd+=["--input","-"]; stdin=json.dumps(payload)
    p=subprocess.run(cmd,input=stdin,capture_output=True,text=True,timeout=300)
    if p.returncode!=0:
        print(f"gh api {method} {ep} rc={p.returncode}"); print(p.stderr[-1000:]); sys.exit(1)
    return json.loads(p.stdout) if p.stdout.strip() else {}
parent=(OUT/"jt-lsremote.txt").read_text().split()[0]; print("parent",parent,flush=True)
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
msg=("ESTADO-JT voicebox solo kaggle: 894 wav, X19R+8Q+1C sha12/12x4, cuota 0 8/8, "
     "API kaggle kernels.get denied probe JT0 93.5s, loops 16074/16075 vivos sin duplicar, disco 97pct")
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
print("JT_PUSH_DONE",sha,flush=True)
