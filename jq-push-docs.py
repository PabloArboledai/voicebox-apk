#!/usr/bin/env python3
"""JQ push docs JP+JQ (push JP interrumpido, parent ef786e0) por API GitHub (gh api, token nunca impreso). Parent verificado, recibo ls-remote."""
import json, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path
OUT=Path(__file__).resolve().parent; REPO="PabloArboledai/voicebox-apk"
FILES=["ESTADO-JP.md","jp0-probe.py","jp0-probe.log","jp0-probe.json",
 "jp1-censo.py","jp1-censo.log","jp1-censo.json","jp2-download.py","jp2-download.log","jp2-download.json",
 "jp3-verify.py","jp3-verify.log","jp3-verify.json","jp4-status.py","jp4-status.log","jp4-status.json",
 "jp-lsremote.txt","jp-lsremote.err","jp-loops.txt","jp-push-docs.py","jp-push-docs.log",
 "ESTADO-JQ.md","jq0-probe.py","jq0-probe.log","jq0-probe.json",
 "jq1-censo.py","jq1-censo.log","jq1-censo.json","jq2-download.py","jq2-download.log","jq2-download.json",
 "jq3-verify.py","jq3-verify.log","jq3-verify.json","jq4-status.py","jq4-status.log","jq4-status.json",
 "jq-lsremote.txt","jq-lsremote.err","jq-loops.txt","jq-loops-antes.txt","jq-relaunch-loops.sh","jq-push-docs.py"]
def gh(method,ep,payload=None):
    cmd=["gh","api","-X",method,ep]; stdin=None
    if payload is not None: cmd+=["--input","-"]; stdin=json.dumps(payload)
    p=subprocess.run(cmd,input=stdin,capture_output=True,text=True,timeout=300)
    if p.returncode!=0:
        print(f"gh api {method} {ep} rc={p.returncode}"); print(p.stderr[-1000:]); sys.exit(1)
    return json.loads(p.stdout) if p.stdout.strip() else {}
parent=(OUT/"jq-lsremote.txt").read_text().split()[0]; print("parent",parent,flush=True)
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
msg=("ESTADO-JP+JQ voicebox solo kaggle: 894 wav, X19R+8Q+1C sha12/12x4, cuota 0 8/8, "
     "push JP interrumpido rescatado, API kaggle kernels.get denied probe JQ0 7.2s, loops JP muertos relanzados unicos setsid 16074/16075, disco 96pct")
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
print("JQ_PUSH_DONE",sha,flush=True)
