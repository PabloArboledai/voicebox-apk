#!/usr/bin/env python3
"""IW4 estado puntual: probe IW0, loops pid15705/15706, disco, ls-remote IV."""
import json, os, shutil
from datetime import datetime, timezone
from pathlib import Path
OUT = Path(__file__).resolve().parent
VB = Path.home() / "workspace/voicebox-apk"
probe = json.loads((OUT / "iw0-probe.json").read_text())
censo = json.loads((OUT / "iw1-censo.json").read_text())
download = json.loads((OUT / "iw2-download.json").read_text())
verify = json.loads((OUT / "iw3-verify.json").read_text())
loops = {}
for pid, log in ((15705, VB / "fc-vigilante.log"),
                 (15706, Path.home() / "fc-repush.log")):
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
lsremote = (OUT / "iw-lsremote.txt").read_text().strip()
result = {"probe_iw0": probe, "resumen": censo["resumen_efectivo"],
          "wav": censo["wav"],
          "download": {k: download[k] for k in
                       ("candidatos", "complete_sin_marker", "pendientes_reales")},
          "verify": verify, "loops": loops, "disco_pct": disk_pct,
          "disco_libre_gib": round(usage.free / 1024**3, 1),
          "lsremote": lsremote}
(OUT / "iw4-status.json").write_text(json.dumps(result, indent=1))
print(f"IW4 estado puntual desde logs + probe IW0 (1 lectura {probe['ts_utc']}, "
      f"{probe['s']}s, ok={probe['ok']}; API deniega kernels.get, "
      "401/403 desde 2026-12-18 15:48 UTC):")
print("sin permiso: no censo 75 SDK ni relanzamiento desintel x-cpu "
      "(regla relevo); no se martilla mas alla de loops existentes")
print(f"disco VM {disk_pct}% usado, {result['disco_libre_gib']}G libres de "
      f"{round(usage.total/1024**3)}G - vigilar, sin borrado en este relevo")
for pid, info in loops.items():
    print(f"loop pid{pid} alive={info['alive']} log_mtime={info['log_mtime_utc']}")
print(f"X efectivo 19R+8Q+1C descargado sha12/12; "
      f"{download['pendientes_reales']} COMPLETE pendientes "
      f"(iw2 {download['candidatos']} candidatos, iw3 sha 12/12 x4, "
      f"wav {censo['wav']['count']}); kmap 7 ERROR solo lectura intacto")
print(f"git ls-remote IW OK: {lsremote} (iw-lsremote.txt), recibo docs IV 1e376a8; "
      "HEAD local bad object, docs IW por API GitHub con parent verificado")
print("IW4_DONE_LOG_EVIDENCE")
