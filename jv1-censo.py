#!/usr/bin/env python3
"""JV1 censo efectivo sin API si JV0 deniega: base ju1 + wav fresco. kmap solo lectura."""
import json
from datetime import datetime, timezone
from pathlib import Path
OUT=Path(__file__).resolve().parent; AUDIO=OUT/"audios/continuo-kaggle"
probe=json.loads((OUT/"jv0-probe.json").read_text())
base=json.loads((OUT/"ju1-censo.json").read_text())
wavs=sorted(AUDIO.glob("*/*.wav")); riff=zero=tb=0
for w in wavs:
    s=w.stat().st_size; tb+=s; zero+=s==0
    h=w.open("rb").read(12); riff+=len(h)==12 and h[:4]==b"RIFF" and h[8:12]==b"WAVE"
wav={"count":len(wavs),"bytes":tb,"riff":riff,"markers":len(list(AUDIO.glob("*/.descargado"))),
 "espera":sorted(p.parent.name for p in AUDIO.glob("*/.espera-descarga")),
 "part":len(list(AUDIO.rglob("*.part"))),"zero":zero}
r={"ts_utc":datetime.now(timezone.utc).isoformat(),"probe_jv0":probe,
 "api":f"probe jv0 ok={probe['ok']} en {probe['s']}s ({probe['ts_utc']}); 401/403 desde 2026-12-18 15:48 UTC; sin censo 75 SDK si deniega",
 "base_ju1_resumen":base["resumen_efectivo"],"resumen_efectivo":base["resumen_efectivo"],
 "quota_8":base["quota_8"],"wav":wav}
(OUT/"jv1-censo.json").write_text(json.dumps(r,indent=1))
print(json.dumps({"resumen":r["resumen_efectivo"],"wav":wav})); print("JV1_DONE")
