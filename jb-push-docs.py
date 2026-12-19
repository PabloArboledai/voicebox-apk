#!/usr/bin/env python3
"""IG push docs por API GitHub (gh api, token nunca impreso).
Parent verificado por ls-remote previo; tree inline, commit, ref, recibo."""
import json, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path
OUT = Path(__file__).resolve().parent
REPO = "PabloArboledai/voicebox-apk"
FILES = ["ESTADO-JB.md",
         "jb0-probe.py", "jb0-probe.log", "jb0-probe.json",
         "jb1-censo.py", "jb1-censo.log", "jb1-censo.json",
         "jb2-download.py", "jb2-download.log", "jb2-download.json",
         "jb3-verify.py", "jb3-verify.log", "jb3-verify.json",
         "jb4-status.py", "jb4-status.log", "jb4-status.json",
         "jb-lsremote.txt", "jb-lsremote.err", "jb-loops.txt",
         "jb-relaunch-loops.sh", "jb-relaunch-loops.log", "jb-push-docs.py"]


def gh_api(method, endpoint, payload=None):
    cmd = ["gh", "api", "-X", method, endpoint]
    stdin = None
    if payload is not None:
        cmd += ["--input", "-"]
        stdin = json.dumps(payload)
    proc = subprocess.run(cmd, input=stdin, capture_output=True,
                          text=True, timeout=300)
    if proc.returncode != 0:
        print(f"gh api {method} {endpoint} rc={proc.returncode}", flush=True)
        print(proc.stderr[-1000:], flush=True)
        sys.exit(1)
    return json.loads(proc.stdout) if proc.stdout.strip() else {}


parent = (OUT / "jb-lsremote.txt").read_text().split()[0]
print("parent", parent, flush=True)
# Verificar parent = ref actual antes de commitear (anti-carrera con otro relevo)
ref = gh_api("GET", f"repos/{REPO}/git/ref/heads/main")
current = ref["object"]["sha"]
if current != parent:
    print(f"ABORT ref actual {current} != parent ls-remote {parent}", flush=True)
    sys.exit(2)
parent_commit = gh_api("GET", f"repos/{REPO}/git/commits/{parent}")
base_tree = parent_commit["tree"]["sha"]
tree_entries = []
for name in FILES:
    content = (OUT / name).read_text()
    tree_entries.append({"path": name, "mode": "100644",
                         "type": "blob", "content": content})
    print("inline", name, len(content.encode()), flush=True)
tree = gh_api("POST", f"repos/{REPO}/git/trees",
              {"base_tree": base_tree, "tree": tree_entries})
now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
identity = {"name": "PabloArboledai",
            "email": "wad-saga-constrain@duck.com", "date": now}
message = ("ESTADO-JB voicebox solo kaggle: 894 wav, X19R+8Q+1C sha12/12x4, "
           "cuota 0 8/8, API kaggle kernels.get denied probe JB0 32.7s "
           "loops muertos relanzados unicos setsid 26160/26161 disco VM 97pct")
commit = gh_api("POST", f"repos/{REPO}/git/commits",
                {"message": message, "tree": tree["sha"],
                 "parents": [parent], "author": identity,
                 "committer": identity})
sha = commit["sha"]
print("commit", sha, flush=True)
gh_api("PATCH", f"repos/{REPO}/git/refs/heads/main",
       {"sha": sha, "force": False})
print("ref_updated", sha, flush=True)
ref = gh_api("GET", f"repos/{REPO}/git/ref/heads/main")
verified = ref["object"]["sha"]
print("ref_verified", verified, flush=True)
proc = subprocess.run(
    ["git", "ls-remote", f"https://github.com/{REPO}.git", "refs/heads/main"],
    capture_output=True, text=True, timeout=300, cwd=str(Path.home()))
remote_sha = proc.stdout.split()[0] if proc.stdout.split() else ""
print(f"ref_verified_lsremote {remote_sha} rc={proc.returncode}", flush=True)
if verified != sha or remote_sha != sha:
    print("ABORT recibo no coincide", flush=True)
    sys.exit(3)
print("JB_PUSH_DONE", sha, flush=True)
