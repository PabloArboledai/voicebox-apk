#!/bin/bash
cd ~/workspace/voicebox-apk || exit 1
START=$(date +%s)
log(){ echo "$(TZ=America/Ciudad_Juarez date '+%F %T %Z') $* elapsed=$(( ($(date +%s)-START)/60 ))min" | tee -a bk2-watch.log; }
check_loops(){
  if ! pgrep -f '[x]-kaggle-vigilante.py' >/dev/null || ! pgrep -f '[x]-repush-loop.sh' >/dev/null; then
    log "loops muertos detectado, relanzando aw-relaunch-loops.sh sin duplicar"
    bash aw-relaunch-loops.sh >> bk2-watch.log 2>&1
  fi
  log "loops: $(pgrep -af '[x]-kaggle-vigilante.py|[x]-repush-loop.sh' | tr '\n' ';')"
}
markers(){ find audios/continuo-kaggle -name .descargado | wc -l; }
sweep(){
  n=$1; check_loops
  log "BARRIDO $n inicio markers=$(markers)"
  ~/.venv-kaggle/bin/python bk2-download.py > "bk2-download-$n.log" 2>&1; rc=$?
  cp bk2-download.json "bk2-download-$n.json" 2>/dev/null
  log "BARRIDO $n fin rc=$rc markers=$(markers) $(grep -E 'BK2 (ANTES|DESPUES)|BK2_DONE' bk2-download-$n.log | tr '\n' ';')"
  grep -E 'COMPLETE|MOVIDO|SKIP_marker|SKIP_restauracion' "bk2-download-$n.log" | tee -a bk2-watch.log || true
}
wait_min(){
  m=$1
  for i in $(seq 1 $m); do
    sleep 60
    if ! pgrep -f '[x]-kaggle-vigilante.py' >/dev/null || ! pgrep -f '[x]-repush-loop.sh' >/dev/null; then check_loops; fi
    log "espera min $i/$m markers=$(markers)"
  done
}
log "BK2_WATCH inicio markers=$(markers) ventana ~35-40min barridos cada ~8min max4"
sweep 1
for n in 2 3 4; do
  elapsed=$(( ($(date +%s)-START)/60 ))
  if [ "$elapsed" -ge 32 ]; then log "ventana cumplida elapsed=${elapsed}min, no barrido $n"; break; fi
  wait_min 8
  sweep $n
done
check_loops
log "BK2_WATCH fin markers=$(markers)"
