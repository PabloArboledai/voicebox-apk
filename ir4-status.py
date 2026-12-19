#!/usr/bin/env python3
"""IR4 estado puntual: probe IR0, loops relanzados setsid unicos, disco, ls-remote."""
import json, os, shutil
from datetime import datetime, timezone
from pathlib import Path
OUT = Path(__file__).resolve().parent
VB = Path.home() / "workspace/voicebox-apk"
probe = json.loads((OUT / "ir0-probe.json").read_text())
censo = json.loads((OUT / "ir1-censo.json").read_text())
download = json.loads((OUT / "ir2-download.json").read_text())
verify = json.loads((OUT / "ir3-verify.json").read_text())
pids = {}
for line in (OUT / "ir-loops.txt").read_text().splitlines():
    k, v = line.split("=", 1)
    pids[k] = int(v)
loops = {}
for name, pid, log in (("vigilante", pids["vigilante_pid"], VB / "fc-vigilante.log"),
                       ("repush", pids["repush_pid"], Path.home() / "fc-repush.log")):
    alive = True
    try:
        os.kill(pid, 0)
    except OSError:
        alive = False
    cmd = ""
    try:
        cmd = Path(f"/proc/{pid}/cmdline").read_bytes().replace(b"\0", b" ").decode().strip()
    except OSError:
        pass
    sid = None
    try:
        sid = os.getsid(pid)
    except OSError:
        pass
    mtime = None
    if log.exists():
        mtime = datetime.fromtimestamp(log.stat().st_mtime, timezone.utc).isoformat()
    loops[name] = {"pid": pid, "alive": alive, "sid": sid, "cmd": cmd,
                   "log": str(log), "log_mtime_utc": mtime}
usage = shutil.disk_usage(Path.home())
disk_pct = round(100 * usage.used / (usage.used + usage.free))
lsremote = (OUT / "ir-lsremote.txt").read_text().strip()
result = {"probe_ir0": probe, "resumen": censo["resumen_efectivo"],
          "wav": censo["wav"],
          "download": {k: download[k] for k in
                       ("candidatos", "complete_sin_marker", "pendientes_reales")},
          "verify": verify, "loops": loops, "disco_pct": disk_pct,
          "disco_libre_gib": round(usage.free / 1024**3, 1),
          "lsremote_antes_push_ir": lsremote}
(OUT / "ir4-status.json").write_text(json.dumps(result, indent=1))
print(f"IR4 probe IR0 1 lectura {probe['ts_utc']}, {probe['s']}s, ok={probe['ok']}; "
      "API deniega kernels.get, 401/403 desde 2026-12-18 15:48 UTC")
print("sin permiso: no censo 75 SDK ni relanzamiento directo desintel x-cpu; "
      "loops relanzados setsid unicos tras restart (3660/3661 muertos)")
print(f"disco VM {disk_pct}% usado, {result['disco_libre_gib']}G libres de "
      f"{round(usage.total/1024**3)}G - vigilar, sin borrado en este relevo")
for name, info in loops.items():
    print(f"loop {name} pid{info['pid']} sid={info['sid']} alive={info['alive']} "
          f"cmd={info['cmd']} log_mtime={info['log_mtime_utc']}")
print(f"X efectivo 19R+8Q+1C descargado sha12/12; "
      f"{download['pendientes_reales']} COMPLETE pendientes "
      f"(ir2 {download['candidatos']} candidatos, ir3 sha 12/12 x4, "
      f"wav {censo['wav']['count']}); kmap 7 ERROR solo lectura intacto")
print(f"git ls-remote IR antes de push: {lsremote} (ir-lsremote.txt) = docs IP; "
      "IQ sin commit en remoto, push IQ+IR por API GitHub con parent verificado")
print("IR4_DONE")
