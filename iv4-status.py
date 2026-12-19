#!/usr/bin/env python3
"""IV4 status: loops/disco/parent remoto (solo lectura)."""
import json, shutil, subprocess
from datetime import datetime, timezone
from pathlib import Path
OUT=Path(__file__).resolve().parent
ps=subprocess.run(["ps","-p","15705,15706","-o","pid,ppid,sid,etime,cmd"],capture_output=True,text=True).stdout
du=shutil.disk_usage(str(OUT))
r={"ts_utc":datetime.now(timezone.utc).isoformat(),"loops_ps":ps,
 "disco":{"total":du.total,"used":du.used,"free":du.free,"pct_used":round(du.used/du.total*100,1)},
 "parent_lsremote":(OUT/"iv-lsremote.txt").read_text().split()[0]}
(OUT/"iv4-status.json").write_text(json.dumps(r,indent=1))
print(json.dumps(r)); print("IV4_DONE")
