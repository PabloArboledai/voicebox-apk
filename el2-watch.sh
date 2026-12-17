#!/bin/bash
export TZ=America/Ciudad_Juarez
cd ~/workspace/voicebox-apk || exit 1
START=$(date +%s)
log(){ echo "$(TZ=America/Ciudad_Juarez date '+%F %T %Z') $* elapsed=$(( ($(date +%s)-START)/60 ))min" | tee -a el2-watch.log; }
check_loops(){
  # EL2: no duplicar vigilante pid4929/repush pid4990 (vivos unicos al arranque EL2 02:04 MST Dec 17, baseline EG wav894 RIFF894/894 bytes975584980 markers35 X15R Y3C+gpuQUEUED .part0 espera0); relanzar unico solo si muerto (re-chequeo pgrep exacto antes de lanzar); oleadas solo via repush existente bajo lock, cero push directo Kaggle.
  if ! pgrep -f 'x-kaggle-vigilante.py$' >/dev/null; then
    log "vigilante MUERTO: relanzando unico"
    setsid ~/.venv-kaggle/bin/python x-kaggle-vigilante.py >> audios/continuo-kaggle/vigilante-x.log 2>&1 < /dev/null &
    sleep 3
  fi
  if ! pgrep -f '^bash x-repush-loop.sh$' >/dev/null; then
    log "repush MUERTO: relanzando unico"
    setsid bash x-repush-loop.sh >> el2-repush.log 2>&1 < /dev/null &
    sleep 3
  fi
  log "loops: $(pgrep -af 'x-kaggle-vigilante.py$|^bash x-repush-loop.sh$' | tr '\n' ';')"
}
markers(){ find audios/continuo-kaggle -name .descargado | wc -l; }
sweep(){
  n=$1; check_loops
  log "BARRIDO $n inicio markers=$(markers)"
  ~/.venv-kaggle/bin/python el2-download.py > "el2-download-$n.log" 2>&1; rc=$?
  cp el2-download.json "el2-download-$n.json" 2>/dev/null
  log "BARRIDO $n fin rc=$rc markers=$(markers) $(grep -E 'EL2 (ANTES|DESPUES)|EL2_DONE' el2-download-$n.log | tr '\n' ';')"
  grep -E 'COMPLETE|MOVIDO|SKIP_marker|SKIP_18wav|SKIP_restauracion' "el2-download-$n.log" | tee -a el2-watch.log || true
}
wait_until_min(){
  target=$1
  while [ $(( ($(date +%s)-START)/60 )) -lt "$target" ]; do
    sleep 60
    if ! pgrep -f 'x-kaggle-vigilante.py$' >/dev/null || ! pgrep -f '^bash x-repush-loop.sh$' >/dev/null; then check_loops; fi
    log "espera hasta min $target markers=$(markers)"
  done
}
log "EL2_WATCH inicio markers=$(markers) 3 barridos Y4+X28=32 inicios aprox 0/5/10min ciclo corto"
sweep 1
wait_until_min 5
sweep 2
wait_until_min 10
sweep 3
check_loops
log "EL2_WATCH fin markers=$(markers)"
