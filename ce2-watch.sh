#!/bin/bash
cd ~/workspace/voicebox-apk || exit 1
START=$(date +%s)
log(){ echo "$(TZ=America/Ciudad_Juarez date '+%F %T %Z') $* elapsed=$(( ($(date +%s)-START)/60 ))min" | tee -a ce2-watch.log; }
check_loops(){
  # CE2: NO relanzar ni duplicar vigilante pid365245/repush pid365846; oleadas solo via repush existente bajo lock, cero push directo. Solo registrar.
  log "loops (solo lectura, sin relanzar): $(pgrep -af 'x-kaggle-vigilante.py$|^bash x-repush-loop.sh$' | tr '\n' ';')"
}
markers(){ find audios/continuo-kaggle -name .descargado | wc -l; }
sweep(){
  n=$1; check_loops
  log "BARRIDO $n inicio markers=$(markers)"
  ~/.venv-kaggle/bin/python ce2-download.py > "ce2-download-$n.log" 2>&1; rc=$?
  cp ce2-download.json "ce2-download-$n.json" 2>/dev/null
  log "BARRIDO $n fin rc=$rc markers=$(markers) $(grep -E 'CE2 (ANTES|DESPUES)|CE2_DONE' ce2-download-$n.log | tr '\n' ';')"
  grep -E 'COMPLETE|MOVIDO|SKIP_marker|SKIP_18wav|SKIP_restauracion' "ce2-download-$n.log" | tee -a ce2-watch.log || true
}
wait_until_min(){
  target=$1
  while [ $(( ($(date +%s)-START)/60 )) -lt "$target" ]; do
    sleep 60
    if ! pgrep -f 'x-kaggle-vigilante.py$' >/dev/null || ! pgrep -f '^bash x-repush-loop.sh$' >/dev/null; then check_loops; fi
    log "espera hasta min $target markers=$(markers)"
  done
}
log "CE2_WATCH inicio markers=$(markers) 3 barridos X28 inicios aprox 0/10/20min"
sweep 1
wait_until_min 10
sweep 2
wait_until_min 20
sweep 3
check_loops
log "CE2_WATCH fin markers=$(markers)"
