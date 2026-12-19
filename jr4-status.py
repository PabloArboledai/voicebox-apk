#!/usr/bin/env python3
"""JR4 status: loops pids jr-loops, disco, parent remoto (solo lectura)."""
import json, shutil, subprocess
from datetime import datetime, timezone
from pathlib import Path
OUT=Path(__file__).resolve().parent
import re
pids=",".join(re.findall(r"(?:vigilante|repush)_pid=(\d+)",(OUT/"jr-loops.txt").read_text()))
ps=subprocess.run(["ps","-p",pids,"-o","pid,ppid,sid,etime,cmd"],capture_output=True,text=True).stdout if pids else "SIN_PIDS"
du=shutil.disk_usage(str(OUT))
r={"ts_utc":datetime.now(timezone.utc).isoformat(),"loops_ps":ps,
 "disco":{"total":du.total,"used":du.used,"free":du.free,"pct_used":round(du.used/du.total*100,1)},
 "parent_lsremote":(OUT/"jr-lsremote.txt").read_text().split()[0]}
(OUT/"jr4-status.json").write_text(json.dumps(r,indent=1))
print(json.dumps(r)); print("JR4_DONE")
