#!/usr/bin/env python3
"""GR push docs a GitHub por API (tree/commit/ref inline), sin git local. Token solo por ruta, nunca impreso."""
import json, time, urllib.request
from pathlib import Path
REPO = "PabloArboledai/voicebox-apk"
GR = Path.home() / "workspace/gr-voicebox-20261218"
BASE = Path.home() / "workspace/voicebox-apk"
FILES = [("gq-push-docs.log", BASE), ("ESTADO-GR.md", GR),
         ("gr0-probe.py", GR), ("gr0-probe.log", GR), ("gr0-probe.json", GR),
         ("gr1-censo.py", GR), ("gr1-censo.log", GR), ("gr1-censo.json", GR),
         ("gr2-download.py", GR), ("gr2-download.log", GR), ("gr2-download.json", GR),
         ("gr3-verify.py", GR), ("gr3-verify.log", GR), ("gr3-verify.json", GR),
         ("gr4-status.log", GR), ("gr4-status.json", GR), ("gr-lsremote.txt", GR),
         ("gr-push-docs.py", GR)]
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
                 {"message": "ESTADO-GR voicebox solo kaggle: 894 wav, X19R+8Q+1C sha12/12x4, cuota 0 8/8, API kaggle kernels.get denied probe GR0 28.9s loops sin duplicar",
                  "tree": tree["sha"], "parents": [parent]})
print("commit", new_commit["sha"], flush=True)
updated = api("PATCH", "/git/refs/heads/main", {"sha": new_commit["sha"]})
print("ref_updated", updated["object"]["sha"], flush=True)
verified = api("GET", "/git/ref/heads/main")
print("ref_verified", verified["object"]["sha"], flush=True)
assert verified["object"]["sha"] == new_commit["sha"]
print("GR_PUSH_DONE", new_commit["sha"])
