#!/usr/bin/env python3
"""JZ push docs JZ (parent 3b0f9a4) por API GitHub (gh api, token nunca impreso). Parent verificado, recibo ls-remote."""
import json, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path
OUT=Path(__file__).resolve().parent; REPO="PabloArboledai/voicebox-apk"
FILES=["ESTADO-JZ.md","jz0-probe.py","jz0-probe.log","jz0-probe.json",
 "jz1-censo.py","jz1-censo.log","jz1-censo.json","jz2-download.py","jz2-download.log","jz2-download.json",
 "jz3-verify.py","jz3-verify.log","jz3-verify.json","jz4-status.py","jz4-status.log","jz4-status.json",
 "jz-lsremote.txt","jz-lsremote.err","jz-loops.txt","jz-loops-ps.txt","jz-relaunch-loops.sh","jz-relaunch-loops.log","jz-push-docs.py"]
def gh(method,ep,payload=None):
    cmd=["gh","api","-X",method,ep]; stdin=None
    if payload is not None: cmd+=["--input","-"]; stdin=json.dumps(payload)
    p=subprocess.run(cmd,input=stdin,capture_output=True,text=True,timeout=300)
    if p.returncode!=0:
        print(f"gh api {method} {ep} rc={p.returncode}"); print(p.stderr[-1000:]); sys.exit(1)
    return json.loads(p.stdout) if p.stdout.strip() else {}
parent=(OUT/"jz-lsremote.txt").read_text().split()[0]; print("parent",parent,flush=True)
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
msg=("ESTADO-JZ voicebox solo kaggle: 894 wav, X19R+8Q+1C sha12/12x4, cuota 0 8/8, "
     "API kaggle kernels.get denied probe JZ0 42.9s, VM reinicio loops relanzados unicos 2461/2462, disco 96pct")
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
print("JZ_PUSH_DONE",sha,flush=True)
