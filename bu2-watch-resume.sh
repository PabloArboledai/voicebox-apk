#!/bin/bash
cd ~/workspace/voicebox-apk || exit 1
START=$(date +%s)
log(){ echo "$(TZ=America/Ciudad_Juarez date '+%F %T %Z') $* elapsed=$(( ($(date +%s)-START)/60 ))min" | tee -a bu2-watch.log; }
check_loops(){ if ! pgrep -f '[x]-kaggle-vigilante.py' >/dev/null || ! pgrep -f '[x]-repush-loop.sh' >/dev/null; then log "loops muertos, relanzando sin duplicar"; bash bu2-relaunch-repush.sh >> bu2-watch.log 2>&1; fi; log "loops: $(pgrep -af '[x]-kaggle-vigilante.py|[x]-repush-loop.sh' | tr '\n' ';')"; }
markers(){ find audios/continuo-kaggle -name .descargado | wc -l; }
sweep(){ n=$1; check_loops; log "BARRIDO $n inicio (reanudado) markers=$(markers)"; ~/.venv-kaggle/bin/python bu2-download.py > "bu2-download-$n.log" 2>&1; rc=$?; cp bu2-download.json "bu2-download-$n.json" 2>/dev/null; log "BARRIDO $n fin rc=$rc markers=$(markers) $(grep -E 'BU2 (ANTES|DESPUES)|BU2_DONE' bu2-download-$n.log | tr '\n' ';')"; grep -E 'COMPLETE|MOVIDO|SKIP_marker|SKIP_restauracion' "bu2-download-$n.log" | tee -a bu2-watch.log || true; }
log "BU2_WATCH_REANUDADO tras runtime restart ~02:19 MST (barrido2 interrumpido, loops relanzados unicos vigilante4714/repush4716) markers=$(markers)"
sweep 2
while [ $(( ($(date +%s)-START)/60 )) -lt 14 ]; do sleep 60; check_loops >/dev/null; log "espera hasta min14 markers=$(markers)"; done
sweep 3
check_loops
log "BU2_WATCH fin markers=$(markers)"
