#!/usr/bin/env python3
"""GD push docs a GitHub por API (blobs/tree/commit/ref), sin git local.
Token solo por ruta ~/.config/github/token, nunca impreso.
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
         "gd-lsremote.txt"]
token = (Path.home() / ".config/github/token").read_text().strip()


def api(method, path, payload=None):
    req = urllib.request.Request(
        f"https://api.github.com/repos/{REPO}{path}",
        method=method,
        data=json.dumps(payload).encode() if payload is not None else None,
        headers={"Authorization": f"Bearer {token}",
                 "Accept": "application/vnd.github+json",
                 "Content-Type": "application/json"})
    for attempt in range(6):
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                return json.loads(r.read())
        except Exception as e:
            print("retry", method, path, attempt, type(e).__name__, flush=True)
            if attempt == 5:
                raise
            time.sleep(10)


ref = api("GET", "/git/ref/heads/main")
parent = ref["object"]["sha"]
print("parent", parent)
commit = api("GET", f"/git/commits/{parent}")
tree_items = []
for name in FILES:
    content = (BASE / name).read_bytes()
    blob = api("POST", "/git/blobs",
               {"content": base64.b64encode(content).decode(), "encoding": "base64"})
    print("blob", name, len(content))
    tree_items.append({"path": name, "mode": "100644", "type": "blob", "sha": blob["sha"]})
tree = api("POST", "/git/trees", {"base_tree": commit["tree"]["sha"], "tree": tree_items})
new_commit = api("POST", "/git/commits",
                 {"message": "ESTADO-GD voicebox solo kaggle: 894 wav, X19R+8Q+1C sha12/12x4, cuota 7/8, API kaggle 401/403",
                  "tree": tree["sha"], "parents": [parent]})
print("commit", new_commit["sha"])
updated = api("PATCH", "/git/refs/heads/main", {"sha": new_commit["sha"]})
print("ref_updated", updated["object"]["sha"])
verified = api("GET", "/git/ref/heads/main")
print("ref_verified", verified["object"]["sha"])
assert verified["object"]["sha"] == new_commit["sha"]
