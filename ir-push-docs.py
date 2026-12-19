#!/usr/bin/env python3
"""IR push docs IQ+IR por API GitHub (gh api, token nunca impreso).
Parent verificado por ls-remote previo; tree inline, commit, ref, recibo."""
import json, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path
OUT = Path(__file__).resolve().parent
REPO = "PabloArboledai/voicebox-apk"
FILES = ["ESTADO-IQ.md",
         "iq0-probe.py", "iq0-probe.log", "iq0-probe.json",
         "iq1-censo.py", "iq1-censo.log", "iq1-censo.json",
         "iq2-download.py", "iq2-download.log", "iq2-download.json",
         "iq3-verify.py", "iq3-verify.log", "iq3-verify.json",
         "iq4-status.py", "iq4-status.log", "iq4-status.json",
         "iq-lsremote.txt", "iq-lsremote.err", "iq-loops.txt",
         "iq-push-docs.py", "iq-push-docs.log",
         "ESTADO-IR.md",
         "ir0-probe.py", "ir0-probe.log", "ir0-probe.json",
         "ir1-censo.py", "ir1-censo.log", "ir1-censo.json",
         "ir2-download.py", "ir2-download.log", "ir2-download.json",
         "ir3-verify.py", "ir3-verify.log", "ir3-verify.json",
         "ir4-status.py", "ir4-status.log", "ir4-status.json",
         "ir-lsremote.txt", "ir-lsremote.err", "ir-loops.txt",
         "ir-relaunch-loops.sh", "ir-relaunch-loops.log",
         "ir-push-docs.py"]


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


parent = (OUT / "ir-lsremote.txt").read_text().split()[0]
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
message = ("ESTADO-IQ+IR voicebox solo kaggle: 894 wav, X19R+8Q+1C sha12/12x4, "
           "cuota 0 8/8, API kaggle kernels.get denied probe IR0 8.2s, "
           "loops 3660/3661 muertos relanzados setsid 15705/15706, "
           "push IQ interrumpido recuperado disco 96pct")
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
remote_sha = ""
for intento in range(3):
    proc = subprocess.run(
        ["git", "ls-remote", f"https://github.com/{REPO}.git", "refs/heads/main"],
        capture_output=True, text=True, timeout=300, cwd=str(Path.home()))
    remote_sha = proc.stdout.split()[0] if proc.stdout.split() else ""
    print(f"ref_verified_lsremote {remote_sha} rc={proc.returncode} intento={intento}", flush=True)
    if remote_sha == sha:
        break
if verified != sha or remote_sha != sha:
    print("ABORT recibo no coincide", flush=True)
    sys.exit(3)
print("IR_PUSH_DONE", sha, flush=True)
