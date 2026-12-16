#!/bin/bash
export TZ=America/Ciudad_Juarez
cd ~/workspace/voicebox-apk || exit 1
START=$(date +%s)
log(){ echo "$(TZ=America/Ciudad_Juarez date '+%F %T %Z') $* elapsed=$(( ($(date +%s)-START)/60 ))min" | tee -a cz2-watch.log; }
check_loops(){
  # CZ2: no duplicar vigilante pid316934/repush pid316935 (vivos unicos al arranque CZ2 21:39 MST, baseline CY wav840 markers32 .part0 espera1; Y fernandocarrerar cpu/cpu2/tpu RUNNING gpu QUEUED, X14R+11Q+3C segun CY1); relanzar unico solo si muerto (re-chequeo pgrep exacto antes de lanzar); oleadas solo via repush existente bajo lock, cero push directo Kaggle.
  if ! pgrep -f 'x-kaggle-vigilante.py$' >/dev/null; then
    log "vigilante MUERTO: relanzando unico"
    setsid ~/.venv-kaggle/bin/python x-kaggle-vigilante.py >> audios/continuo-kaggle/vigilante-x.log 2>&1 < /dev/null &
    sleep 3
  fi
  if ! pgrep -f '^bash x-repush-loop.sh$' >/dev/null; then
    log "repush MUERTO: relanzando unico"
    setsid bash x-repush-loop.sh >> cz2-repush.log 2>&1 < /dev/null &
    sleep 3
  fi
  log "loops: $(pgrep -af 'x-kaggle-vigilante.py$|^bash x-repush-loop.sh$' | tr '\n' ';')"
}
markers(){ find audios/continuo-kaggle -name .descargado | wc -l; }
sweep(){
  n=$1; check_loops
  log "BARRIDO $n inicio markers=$(markers)"
  ~/.venv-kaggle/bin/python cz2-download.py > "cz2-download-$n.log" 2>&1; rc=$?
  cp cz2-download.json "cz2-download-$n.json" 2>/dev/null
  log "BARRIDO $n fin rc=$rc markers=$(markers) $(grep -E 'CZ2 (ANTES|DESPUES)|CZ2_DONE' cz2-download-$n.log | tr '\n' ';')"
  grep -E 'COMPLETE|MOVIDO|SKIP_marker|SKIP_18wav|SKIP_12wav|SKIP_restauracion' "cz2-download-$n.log" | tee -a cz2-watch.log || true
}
wait_until_min(){
  target=$1
  while [ $(( ($(date +%s)-START)/60 )) -lt "$target" ]; do
    sleep 60
    if ! pgrep -f 'x-kaggle-vigilante.py$' >/dev/null || ! pgrep -f '^bash x-repush-loop.sh$' >/dev/null; then check_loops; fi
    log "espera hasta min $target markers=$(markers)"
  done
}
log "CZ2_WATCH inicio markers=$(markers) 3 barridos Y4+X28=32 inicios aprox 0/10/20min"
sweep 1
wait_until_min 10
sweep 2
wait_until_min 20
sweep 3
check_loops
log "CZ2_WATCH fin markers=$(markers)"
