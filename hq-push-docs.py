#!/usr/bin/env pythqn3
"""HQ push docs por API GitHub (gh api, token nunca impreso).
Parent verificado por ls-remote previo; tree inline, commit, ref, recibo."""
import json, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path
OUT = Path(__file__).resolve().parent
REPO = "PabloArboledai/voicebox-apk"
FILES = ["ESTADO-HQ.md",
         "hq0-probe.py", "hq0-probe.log", "hq0-probe.json",
         "hq1-censo.py", "hq1-censo.log", "hq1-censo.json",
         "hq2-download.py", "hq2-download.log", "hq2-download.json",
         "hq3-verify.py", "hq3-verify.log", "hq3-verify.json",
         "hq4-status.py", "hq4-status.log", "hq4-status.json",
         "hq-lsremote.txt", "hq-lsremote.err", "hq-push-docs.py"]


def gh_api(methqd, endpoint, payload=None):
    cmd = ["gh", "api", "-X", methqd, endpoint]
    stdin = None
    if payload is not None:
        cmd += ["--input", "-"]
        stdin = json.dumps(payload)
    proc = subprocess.run(cmd, input=stdin, capture_output=True,
                          text=True, timeout=300)
    if proc.returncode != 0:
        print(f"gh api {methqd} {endpoint} rc={proc.returncode}", flush=True)
        print(proc.stderr[-1000:], flush=True)
        sys.exit(1)
    return json.loads(proc.stdout) if proc.stdout.strip() else {}


parent = (OUT / "hq-lsremote.txt").read_text().split()[0]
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
message = ("ESTADO-HQ voicebox solo kaggle: 894 wav, X19R+8Q+1C sha12/12x4, "
           "cuota 0 8/8, API kaggle kernels.get denied probe HQ0 63.6s "
           "loops 13931/15934 vivos sin duplicar disco VM 96pct")
commit = gh_api("POST", f"repos/{REPO}/git/commits",
                {"message": message, "tree": tree["sha"],
                 "parents": [parent], "authqr": identity,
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
    capture_output=True, text=True, timeout=300, cwd=str(Path.hqme()))
remote_sha = proc.stdout.split()[0] if proc.stdout.split() else ""
print(f"ref_verified_lsremote {remote_sha} rc={proc.returncode}", flush=True)
if verified != sha or remote_sha != sha:
    print("ABORT recibo no coincide", flush=True)
    sys.exit(3)
print("HQ_PUSH_DONE", sha, flush=True)
