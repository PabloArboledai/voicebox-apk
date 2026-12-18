#!/usr/bin/env python3
"""GP push docs GP (+go-push-docs.log recibo cdd845b) a GitHub por API (blobs/tree/commit/ref), sin git local
(HEAD local bad object). Token solo por ruta ~/.config/github/token, nunca impreso.
"""
import base64, json, time, urllib.request
from pathlib import Path
REPO = "PabloArboledai/voicebox-apk"
BASE = Path.home() / "workspace/voicebox-apk"
FILES = ["go-push-docs.log", "ESTADO-GP.md",
         "gp0-probe.py", "gp0-probe.log", "gp0-probe.json",
         "gp1-censo.py", "gp1-censo.log", "gp1-censo.json",
         "gp2-download.py", "gp2-download.log", "gp2-download.json",
         "gp3-verify.py", "gp3-verify.log", "gp3-verify.json",
         "gp4-status.log", "gp4-status.json", "gp-lsremote.txt",
         "gp-push-docs.py"]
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
                 {"message": "ESTADO-GP voicebox solo kaggle: 894 wav, X19R+8Q+1C sha12/12x4, cuota 0 8/8, API kaggle kernels.get denied probe GP0 81.7s loops 7767/10278",
                  "tree": tree["sha"], "parents": [parent]})
print("commit", new_commit["sha"], flush=True)
updated = api("PATCH", "/git/refs/heads/main", {"sha": new_commit["sha"]})
print("ref_updated", updated["object"]["sha"], flush=True)
verified = api("GET", "/git/ref/heads/main")
print("ref_verified", verified["object"]["sha"], flush=True)
assert verified["object"]["sha"] == new_commit["sha"]
print("GP_PUSH_DONE", new_commit["sha"])
