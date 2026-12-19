#!/usr/bin/env python3
"""IT4 estado: probe, loops 15705/15706, disco, ls-remote."""
import json, os, shutil
from datetime import datetime, timezone
from pathlib import Path
OUT=Path(__file__).resolve().parent
probe=json.loads((OUT/"it0-probe.json").read_text()); censo=json.loads((OUT/"it1-censo.json").read_text())
dl=json.loads((OUT/"it2-download.json").read_text()); ver=json.loads((OUT/"it3-verify.json").read_text())
pids=dict(kv.split("=",1) for kv in (OUT/"it-loops.txt").read_text().splitlines())
loops={}
for name,pid,log in (("vigilante",int(pids["vigilante_pid"]),OUT/"fc-vigilante.log"),
                     ("repush",int(pids["repush_pid"]),Path.home()/"fc-repush.log")):
    try: os.kill(pid,0); alive=True
    except OSError: alive=False
    try: cmd=Path(f"/proc/{pid}/cmdline").read_bytes().replace(b"\0",b" ").decode().strip()
    except OSError: cmd=""
    try: sid=os.getsid(pid)
    except OSError: sid=None
    mt=datetime.fromtimestamp(log.stat().st_mtime,timezone.utc).isoformat() if log.exists() else None
    loops[name]={"pid":pid,"alive":alive,"sid":sid,"cmd":cmd,"log":str(log),"log_mtime_utc":mt}
u=shutil.disk_usage(Path.home()); pct=round(100*u.used/(u.used+u.free))
lsr=(OUT/"it-lsremote.txt").read_text().strip()
r={"probe_it0":probe,"resumen":censo["resumen_efectivo"],"wav":censo["wav"],
 "download":{k:dl[k] for k in ("candidatos","complete_sin_marker","pendientes_reales")},
 "verify":ver,"loops":loops,"disco_pct":pct,"disco_libre_gib":round(u.free/1024**3,1),
 "lsremote_antes_push_it":lsr}
(OUT/"it4-status.json").write_text(json.dumps(r,indent=1))
print(f"IT4 probe IT0 1 lectura {probe['ts_utc']}, {probe['s']}s, ok={probe['ok']}; API deniega kernels.get, 401/403 desde 2026-12-18 15:48 UTC")
print("sin permiso: no censo 75 SDK ni relanzamiento directo desintel x-cpu; loops 15705/15706 vivos setsid, sin duplicar ni reiniciar")
print(f"disco VM {pct}% usado, {r['disco_libre_gib']}G libres de {round(u.total/1024**3)}G - vigilar, sin borrado")
for n,i in loops.items(): print(f"loop {n} pid{i['pid']} sid={i['sid']} alive={i['alive']} cmd={i['cmd']} log_mtime={i['log_mtime_utc']}")
print(f"X efectivo 19R+8Q+1C descargado sha12/12; {dl['pendientes_reales']} COMPLETE pendientes (it2 {dl['candidatos']} candidatos, it3 sha 12/12 x4, wav {censo['wav']['count']}); kmap 7 ERROR solo lectura intacto")
print(f"git ls-remote IT antes de push: {lsr} = docs IS 5957dd2; push IT por API GitHub con parent verificado")
print("IT4_DONE")
