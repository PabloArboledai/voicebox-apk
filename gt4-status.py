#!/usr/bin/env python3
"""GT4 estado puntual loops/API/docs, solo lectura local."""
import json, subprocess
from pathlib import Path
OUT=Path.home()/"workspace/gt-voicebox-20261218"
ps=subprocess.run(["bash","-c","ps aux | grep -E 'fc-vigilante.py|fc-repush-loop' | grep -v grep"],capture_output=True,text=True).stdout.strip().splitlines()
def tail(p,n=3):
    lines=Path(p).read_text(errors="replace").splitlines(); return lines[-n:]
r={"probe_gt0_s":40.1,"probe_gt0_ts_utc":"2026-12-18T22:53:16Z","api":"kernels.get denied",
"gs":"gs-voicebox-20261218 vacio, sin ESTADO-GS (error runtime DB)",
"loops_muertos_verificado":"vigilante log 22:13:10 UTC, repush 22:11:52 UTC, ps vacio 22:54:31 UTC",
"loops_relanzados_setsids_unicos":{"vigilante_pid":78285,"repush_pid":78284,"inicio_utc":"2026-12-18T22:54:32Z","ps":ps},
"vigilante_tail":tail(Path.home()/"workspace/voicebox-apk/fc-vigilante.log"),
"repush_tail":tail(Path.home()/"fc-repush.log",6),
"lsremote_main":"5f94f398b6ba74d26c1acd9d301b4e48766bf2fa","docs_gr":"5f94f398b6ba74d26c1acd9d301b4e48766bf2fa",
"wav":894,"x":"19R+8Q+1C","complete_pendientes":0,"kmap":"7 ERROR solo lectura"}
(OUT/"gt4-status.json").write_text(json.dumps(r,indent=1,ensure_ascii=False))
print(json.dumps(r,ensure_ascii=False)); print("GT4_DONE")
