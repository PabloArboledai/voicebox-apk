#!/bin/bash
export TZ=America/Ciudad_Juarez
cd ~/workspace/voicebox-apk || exit 1
START=$(date +%s)
log(){ echo "$(TZ=America/Ciudad_Juarez date '+%F %T %Z') $* elapsed=$(( ($(date +%s)-START)/60 ))min" | tee -a en2-watch.log; }
check_loops(){
  # EN2: no duplicar vigilante pid12205/repush pid12207 (vivos unicos al arranque EN2 10:13 MST Dec 17, baseline EL wav894 RIFF894/894 bytes975584980 X0R+24Q+4C Y3C+gpuQUEUED); relanzar unico solo si muerto (re-chequeo pgrep exacto antes de lanzar); oleadas solo via repush existente bajo lock, cero push directo Kaggle.
  if ! pgrep -f 'x-kaggle-vigilante.py$' >/dev/null; then
    log "vigilante MUERTO: relanzando unico"
    setsid ~/.venv-kaggle/bin/python x-kaggle-vigilante.py >> audios/continuo-kaggle/vigilante-x.log 2>&1 < /dev/null &
    sleep 3
  fi
  if ! pgrep -f '^bash x-repush-loop.sh$' >/dev/null; then
    log "repush MUERTO: relanzando unico"
    setsid bash x-repush-loop.sh >> en-repush.log 2>&1 < /dev/null &
    sleep 3
  fi
  log "loops: $(pgrep -af 'x-kaggle-vigilante.py$|^bash x-repush-loop.sh$' | tr '\n' ';')"
}
markers(){ find audios/continuo-kaggle -name .descargado | wc -l; }
sweep(){
  n=$1; check_loops
  log "BARRIDO $n inicio markers=$(markers)"
  ~/.venv-kaggle/bin/python en2-download.py > "en2-download-$n.log" 2>&1; rc=$?
  cp en2-download.json "en2-download-$n.json" 2>/dev/null
  log "BARRIDO $n fin rc=$rc markers=$(markers) $(grep -E 'EN2 (ANTES|DESPUES)|EN2_DONE' en2-download-$n.log | tr '\n' ';')"
  grep -E 'COMPLETE|MOVIDO|SKIP_marker|SKIP_18wav|SKIP_restauracion' "en2-download-$n.log" | tee -a en2-watch.log || true
}
wait_until_min(){
  target=$1
  while [ $(( ($(date +%s)-START)/60 )) -lt "$target" ]; do
    sleep 60
    if ! pgrep -f 'x-kaggle-vigilante.py$' >/dev/null || ! pgrep -f '^bash x-repush-loop.sh$' >/dev/null; then check_loops; fi
    log "espera hasta min $target markers=$(markers)"
  done
}
log "EN2_WATCH inicio markers=$(markers) 3 barridos Y4+X28=32 inicios aprox 0/5/10min ciclo corto"
sweep 1
wait_until_min 5
sweep 2
wait_until_min 10
sweep 3
check_loops
log "EN2_WATCH fin markers=$(markers)"
