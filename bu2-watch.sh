#!/bin/bash
cd ~/workspace/voicebox-apk || exit 1
START=$(date +%s)
log(){ echo "$(TZ=America/Ciudad_Juarez date '+%F %T %Z') $* elapsed=$(( ($(date +%s)-START)/60 ))min" | tee -a bu2-watch.log; }
check_loops(){
  if ! pgrep -f 'x-kaggle-vigilante.py$' >/dev/null || ! pgrep -f '^bash x-repush-loop.sh$' >/dev/null; then
    log "loops muertos detectado, relanzando aw-relaunch-loops.sh sin duplicar"
    bash bu2-relaunch-repush.sh >> bu2-watch.log 2>&1
  fi
  log "loops: $(pgrep -af 'x-kaggle-vigilante.py$|^bash x-repush-loop.sh$' | tr '\n' ';')"
}
markers(){ find audios/continuo-kaggle -name .descargado | wc -l; }
sweep(){
  n=$1; check_loops
  log "BARRIDO $n inicio markers=$(markers)"
  ~/.venv-kaggle/bin/python bu2-download.py > "bu2-download-$n.log" 2>&1; rc=$?
  cp bu2-download.json "bu2-download-$n.json" 2>/dev/null
  log "BARRIDO $n fin rc=$rc markers=$(markers) $(grep -E 'BU2 (ANTES|DESPUES)|BU2_DONE' bu2-download-$n.log | tr '\n' ';')"
  grep -E 'COMPLETE|MOVIDO|SKIP_marker|SKIP_restauracion' "bu2-download-$n.log" | tee -a bu2-watch.log || true
}
wait_until_min(){
  target=$1
  while [ $(( ($(date +%s)-START)/60 )) -lt "$target" ]; do
    sleep 60
    if ! pgrep -f 'x-kaggle-vigilante.py$' >/dev/null || ! pgrep -f '^bash x-repush-loop.sh$' >/dev/null; then check_loops; fi
    log "espera hasta min $target markers=$(markers)"
  done
}
log "BU2_WATCH inicio markers=$(markers) ventana ~35-40min 3 barridos inicios aprox 0/14/28min"
sweep 1
wait_until_min 14
sweep 2
wait_until_min 28
sweep 3
check_loops
log "BU2_WATCH fin markers=$(markers)"
