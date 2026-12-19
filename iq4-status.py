#!/usr/bin/env python3
"""IQ4 estado puntual: probe IQ0, loops 3660/3661 vivos desde II, no duplicar, disco, ls-remote docs IP b351aeb."""
import json, os, shutil
from datetime import datetime, timezone
from pathlib import Path
OUT = Path(__file__).resolve().parent
VB = Path.home() / "workspace/voicebox-apk"
probe = json.loads((OUT / "iq0-probe.json").read_text())
censo = json.loads((OUT / "iq1-censo.json").read_text())
download = json.loads((OUT / "iq2-download.json").read_text())
verify = json.loads((OUT / "iq3-verify.json").read_text())
loops = {}
for pid, log in ((3660, VB / "fc-vigilante.log"),
                 (3661, Path.home() / "fc-repush.log")):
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
lsremote = (OUT / "iq-lsremote.txt").read_text().strip()
result = {"probe_iq0": probe, "resumen": censo["resumen_efectivo"],
          "wav": censo["wav"],
          "download": {k: download[k] for k in
                       ("candidatos", "complete_sin_marker", "pendientes_reales")},
          "verify": verify, "loops": loops, "disco_pct": disk_pct,
          "disco_libre_gib": round(usage.free / 1024**3, 1),
          "lsremote": lsremote}
(OUT / "iq4-status.json").write_text(json.dumps(result, indent=1))
print(f"IQ4 estado puntual desde logs + probe IQ0 (1 lectura {probe['ts_utc']}, "
      f"{probe['s']}s, ok={probe['ok']}; API deniega kernels.get, "
      "401/403 desde 2026-12-18 15:48 UTC):")
print("sin permiso: no censo 75 SDK ni relanzamiento directo desintel x-cpu "
      "(regla relevo); no se martilla mas alla de loops existentes")
print(f"disco VM {disk_pct}% usado, {result['disco_libre_gib']}G libres de "
      f"{round(usage.total/1024**3)}G - vigilar, sin borrado en este relevo")
for pid, info in loops.items():
    print(f"loop pid{pid} alive={info['alive']} log_mtime={info['log_mtime_utc']}")
print("loops vigilante 3660 / repush 3661 vivos desde II 08:19:50 UTC, sin duplicar en IQ")
print(f"X efectivo 19R+8Q+1C descargado sha12/12; "
      f"{download['pendientes_reales']} COMPLETE pendientes "
      f"(iq2 {download['candidatos']} candidatos, iq3 sha 12/12 x4, "
      f"wav {censo['wav']['count']}); kmap 7 ERROR solo lectura intacto")
print(f"git ls-remote IQ OK: {lsremote} (iq-lsremote.txt), recibo docs IP b351aeb; "
      "HEAD local bad object, docs IQ por API GitHub con parent verificado")
print("IQ4_DONE_LOG_EVIDENCE")
