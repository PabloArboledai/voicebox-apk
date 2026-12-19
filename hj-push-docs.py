#!/usr/bin/env python3
"""HJ push docs HI (parent HI 7bddb30) a GitHub por API (blobs/tree/commit/ref), sin git local
(HEAD local bad object). Token solo por ruta ~/.config/github/token, nunca impreso.
"""
import base64, json, time, urllib.request
from pathlib import Path
REPO = "PabloArboledai/voicebox-apk"
BASE = Path.home() / "workspace/voicebox-apk"
FILES = ["ESTADO-HJ.md",
         "hj0-probe.py", "hj0-probe.log", "hj0-probe.json",
         "hj1-censo.py", "hj1-censo.log", "hj1-censo.json",
         "hj2-download.py", "hj2-download.log", "hj2-download.json",
         "hj3-verify.py", "hj3-verify.log", "hj3-verify.json",
         "hj4-status.log", "hj4-status.json", "hj-lsremote.txt", "hj-lsremote.err",
         "hj-push-docs.py"]
token = (Path.home() / ".config/github/token").read_text().strip()

def api(method, path, payload=None):
    for attempt in range(8):
        req = urllib.request.Request(
            f"https://api.github.com/repos/{REPO}{path}", method=method,
            data=json.dumps(payload).encode() if payload is not None else None,
            headers={"Authorization": f"Bearer {token}",
                     "Accept": "application/vnd.github+json",
                     "Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                return json.loads(r.read())
        except Exception as e:
            print("retry", method, path, attempt, type(e).__name__, flush=True)
            if attempt == 7:
                raise
            time.sleep(15)

ref = api("GET", "/git/ref/heads/main")
parent = ref["object"]["sha"]
print("parent", parent, flush=True)
commit = api("GET", f"/git/commits/{parent}")
# Intento 1 por blobs: ~2-3 min/archivo + RemoteDisconnected (log intento1).
# Intento 2: un solo POST /git/trees con content inline por archivo.
tree_items = []
for name in FILES:
    content = (BASE / name).read_text(errors="surrogateescape")
    print("inline", name, len(content), flush=True)
    tree_items.append({"path": name, "mode": "100644", "type": "blob", "content": content})
tree = api("POST", "/git/trees", {"base_tree": commit["tree"]["sha"], "tree": tree_items})
new_commit = api("POST", "/git/commits",
                 {"message": "ESTADO-HJ voicebox solo kaggle: 894 wav, X19R+8Q+1C sha12/12x4, cuota 0 8/8, API kaggle kernels.get denied probe HJ0 12.1s loops 7151/8005 muertos relanzados 13931/15934 sin duplicar disco VM 96pct",
                  "tree": tree["sha"], "parents": [parent]})
print("commit", new_commit["sha"], flush=True)
updated = api("PATCH", "/git/refs/heads/main", {"sha": new_commit["sha"]})
print("ref_updated", updated["object"]["sha"], flush=True)
verified = api("GET", "/git/ref/heads/main")
print("ref_verified", verified["object"]["sha"], flush=True)
assert verified["object"]["sha"] == new_commit["sha"]
import subprocess
r = subprocess.run(["git","ls-remote","https://github.com/PabloArboledai/voicebox-apk.git","refs/heads/main"], capture_output=True, text=True, timeout=300)
print("ref_verified_lsremote", r.stdout.split()[0] if r.stdout.split() else "", "rc="+str(r.returncode), flush=True)
assert r.returncode == 0 and r.stdout.split()[0] == new_commit["sha"]
print("HJ_PUSH_DONE", new_commit["sha"])
