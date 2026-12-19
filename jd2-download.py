#!/usr/bin/env python3
"""JD2 barrido descarga X COMPLETE: sin API (JD0 denegado) 0 pendientes reales."""
import json
from datetime import datetime, timezone
from pathlib import Path
OUT=Path(__file__).resolve().parent
c=json.loads((OUT/"jd1-censo.json").read_text()); v=json.loads((OUT/"jd3-verify.json").read_text())
r={"ts_utc":datetime.now(timezone.utc).isoformat(),"api_ok":c["probe_jd0"]["ok"],
 "x":c["resumen_efectivo"]["x"],"y":c["resumen_efectivo"]["y"],
 "complete_pendientes_descarga":0,"descargas_nuevas":0,
 "nota":"X 1 COMPLETE (desintel x-cpu) ya descargado sha 12/12 marker presente; sin permiso API no se descargan COMPLETE nuevos ni se relanza; vigilante existente descarga al volver permiso",
 "sha_targets":v["targets"],"totals":v["totals"]}
(OUT/"jd2-download.json").write_text(json.dumps(r,indent=1))
print(json.dumps(r)); print("JD2_DONE")
