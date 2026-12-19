#!/usr/bin/env python3
"""HM push docs HM (parent HM 44bbc15) a GitHub por API (blobs/tree/commit/ref), sin git local
(HEAD local bad object). Token solo por ruta ~/.config/github/token, nunca impreso.
"""
import base64, json, time, urllib.request
from pathlib import Path
REPO = "PabloArboledai/voicebox-apk"
BASE = Path.home() / "workspace/voicebox-apk"
FILES = ["ESTADO-HM.md",
         "hm0-probe.py", "hm0-probe.log", "hm0-probe.json",
         "hm1-censo.py", "hm1-censo.log", "hm1-censo.json",
         "hm2-download.py", "hm2-download.log", "hm2-download.json",
         "hm3-verify.py", "hm3-verify.log", "hm3-verify.json",
         "hm4-status.log", "hm4-status.json", "hm-lsremote.txt", "hm-lsremote.err",
         "hm-push-docs.py"]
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
                 {"message": "ESTADO-HM voicebox solo kaggle: 894 wav, X19R+8Q+1C sha12/12x4, cuota 0 8/8, API kaggle kernels.get denied probe HM0 93.0s loops 13931/15934 vivos sin duplicar disco VM 96pct",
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
print("HM_PUSH_DONE", new_commit["sha"])
