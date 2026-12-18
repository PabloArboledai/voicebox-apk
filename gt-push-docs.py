#!/usr/bin/env python3
"""GR push docs a GitHub por API (tree/commit/ref inline), sin git local. Token solo por ruta, nunca impreso."""
import json, time, urllib.request
from pathlib import Path
REPO = "PabloArboledai/voicebox-apk"
GT = Path.home() / "workspace/gt-voicebox-20261218"
BASE = Path.home() / "workspace/voicebox-apk"
GRDIR = Path.home() / "workspace/gr-voicebox-20261218"
FILES = [("gr-push-docs.log", GRDIR), ("ESTADO-GT.md", GT),
         ("gt0-probe.py", GT), ("gt0-probe.log", GT), ("gt0-probe.json", GT),
         ("gt1-censo.py", GT), ("gt1-censo.log", GT), ("gt1-censo.json", GT),
         ("gt2-download.py", GT), ("gt2-download.log", GT), ("gt2-download.json", GT),
         ("gt3-verify.py", GT), ("gt3-verify.log", GT), ("gt3-verify.json", GT),
         ("gt4-status.py", GT), ("gt4-status.log", GT), ("gt4-status.json", GT), ("gt-lsremote.txt", GT),
         ("gt-push-docs.py", GT)]
token = (Path.home() / ".config/github/token").read_text().strip()
def api(method, path, payload=None):
    for attempt in range(8):
        req = urllib.request.Request(
            f"https://api.github.com/repos/{REPO}{path}", method=method,
            data=json.dumps(payload).encode() if payload is not None else None,
            headers={"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json",
                     "Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                return json.loads(r.read())
        except Exception as e:
            print("retry", method, path, attempt, type(e).__name__, flush=True)
            if attempt == 7: raise
            time.sleep(15)
ref = api("GET", "/git/ref/heads/main"); parent = ref["object"]["sha"]
print("parent", parent, flush=True)
commit = api("GET", f"/git/commits/{parent}")
tree_items = []
for name, src in FILES:
    content = (src / name).read_text(errors="surrogateescape")
    print("inline", name, len(content), flush=True)
    tree_items.append({"path": name, "mode": "100644", "type": "blob", "content": content})
tree = api("POST", "/git/trees", {"base_tree": commit["tree"]["sha"], "tree": tree_items})
new_commit = api("POST", "/git/commits",
                 {"message": "ESTADO-GT voicebox solo kaggle: 894 wav, X19R+8Q+1C sha12/12x4, cuota 0 8/8, API kaggle kernels.get denied probe GT0 40.1s, loops muertos relanzados setsid unicos pid78285/78284, GS vacio",
                  "tree": tree["sha"], "parents": [parent]})
print("commit", new_commit["sha"], flush=True)
updated = api("PATCH", "/git/refs/heads/main", {"sha": new_commit["sha"]})
print("ref_updated", updated["object"]["sha"], flush=True)
verified = api("GET", "/git/ref/heads/main")
print("ref_verified", verified["object"]["sha"], flush=True)
assert verified["object"]["sha"] == new_commit["sha"]
print("GT_PUSH_DONE", new_commit["sha"])
