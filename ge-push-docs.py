#!/usr/bin/env python3
"""GE push docs GD+GE a GitHub por API (blobs/tree/commit/ref), sin git local
(HEAD local bad object). Token solo por ruta ~/.config/github/token, nunca impreso.
"""
import base64, json, time, urllib.request
from pathlib import Path
REPO = "PabloArboledai/voicebox-apk"
BASE = Path.home() / "workspace/voicebox-apk"
FILES = ["ESTADO-GD.md",
         "gd1-censo.py", "gd1-censo.log", "gd1-censo.json", "gd1b-merge.py",
         "gd2-download.py", "gd2-download.log", "gd2-download.json",
         "gd3-verify.py", "gd3-verify.log", "gd3-verify.json",
         "gd4-status.py", "gd4-status.log", "gd4-status.json",
         "gd-lsremote.txt", "gd-push-docs.py", "gd-push-docs.log",
         "ESTADO-GE.md",
         "ge0-probe.py", "ge0-probe.log", "ge0-probe.json",
         "ge1-censo.py", "ge1-censo.log", "ge1-censo.json",
         "ge2-download.py", "ge2-download.log", "ge2-download.json",
         "ge3-verify.py", "ge3-verify.log", "ge3-verify.json",
         "ge4-status.log", "ge4-status.json", "ge-lsremote.txt",
         "ge-push-docs.py", "ge-push-docs-blobs-intento1.log"]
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
                 {"message": "ESTADO-GD+GE voicebox solo kaggle: 894 wav, X19R+8Q+1C sha12/12x4, cuota 0 8/8, API kaggle 401/403 probe timeout",
                  "tree": tree["sha"], "parents": [parent]})
print("commit", new_commit["sha"], flush=True)
updated = api("PATCH", "/git/refs/heads/main", {"sha": new_commit["sha"]})
print("ref_updated", updated["object"]["sha"], flush=True)
verified = api("GET", "/git/ref/heads/main")
print("ref_verified", verified["object"]["sha"], flush=True)
assert verified["object"]["sha"] == new_commit["sha"]
print("GE_PUSH_DONE", new_commit["sha"])
