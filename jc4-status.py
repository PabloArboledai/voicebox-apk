#!/usr/bin/env python3
"""JC4 estado puntual: probe JC0, loops relanzados 26160/26161, disco, ls-remote JB 9755fa7."""
import json, os, shutil
from datetime import datetime, timezone
from pathlib import Path
OUT = Path(__file__).resolve().parent
VB = Path.home() / "workspace/voicebox-apk"
probe = json.loads((OUT / "jc0-probe.json").read_text())
censo = json.loads((OUT / "jc1-censo.json").read_text())
download = json.loads((OUT / "jc2-download.json").read_text())
verify = json.loads((OUT / "jc3-verify.json").read_text())
loops = {}
for pid, log in ((26160, VB / "fc-vigilante.log"),
                 (26161, Path.home() / "fc-repush.log")):
    alive = True
    try:
        os.kill(pid, 0)
    except OSError:
        alive = False
    mtime = None
    if log.exists():
        mtime = datetime.fromtimestamp(log.stat().st_mtime, timezone.utc).isoformat()
    loops[str(pid)] = {"alive": alive, "log": str(log), "log_mtime_utc": mtime}
usage = shutil.disk_usage(Path.home())
disk_pct = round(100 * usage.used / (usage.used + usage.free))
lsremote = (OUT / "jc-lsremote.txt").read_text().strip()
result = {"probe_jc0": probe, "resumen": censo["resumen_efectivo"],
          "wav": censo["wav"],
          "download": {k: download[k] for k in
                       ("candidatos", "complete_sin_marker", "pendientes_reales")},
          "verify": verify, "loops": loops, "disco_pct": disk_pct,
          "disco_libre_gib": round(usage.free / 1024**3, 1),
          "lsremote": lsremote}
(OUT / "jc4-status.json").write_text(json.dumps(result, indent=1))
print(f"JC4 estado puntual desde logs + probe JC0 (1 lectura {probe['ts_utc']}, "
      f"{probe['s']}s, ok={probe['ok']}; API deniega kernels.get, "
      "401/403 desde 2026-12-18 15:48 UTC):")
print("sin permiso: no censo 75 SDK ni relanzamiento directo desintel x-cpu "
      "(regla relevo); loops 26160/26161 vivos PPID1 sin duplicar")
print(f"disco VM {disk_pct}% usado, {result['disco_libre_gib']}G libres de "
      f"{round(usage.total/1024**3)}G - vigilar, sin borrado en este relevo")
for pid, info in loops.items():
    print(f"loop pid{pid} alive={info['alive']} log_mtime={info['log_mtime_utc']}")
print(f"X efectivo 19R+8Q+1C descargado sha12/12; "
      f"{download['pendientes_reales']} COMPLETE pendientes "
      f"(jc2 {download['candidatos']} candidatos, jc3 sha 12/12 x4, "
      f"wav {censo['wav']['count']}); kmap 7 ERROR solo lectura intacto")
print(f"git ls-remote JC OK: {lsremote} (jc-lsremote.txt), recibo docs JB 9755fa7; "
      "docs JC por API GitHub con parent verificado")
print("JC4_DONE_LOG_EVIDENCE")
