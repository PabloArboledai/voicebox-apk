#!/bin/bash
# CM2 reanudacion 2026-12-15 13:35 MST: cm2-watch barrido2 interrumpido SIGTERM
# ~13:32 MST (entorno reiniciado; vigilante pid3367/repush pid3368 muertos,
# conteo intacto wav840 markers31 .part0 espera2). Relanza unico cada loop
# solo si muerto con re-chequeo pgrep exacto (no duplicar); oleadas solo via
# repush existente bajo lock kaggle-testing, cero push directo. Completa
# barridos 2 (rehecho) y 3, inicios separados ~10min.
export TZ=America/Ciudad_Juarez
cd ~/workspace/voicebox-apk || exit 1
START=$(date +%s)
log(){ echo "$(TZ=America/Ciudad_Juarez date '+%F %T %Z') $* elapsed=$(( ($(date +%s)-START)/60 ))min" | tee -a cm2-watch.log; }
check_loops(){
  if ! pgrep -f 'x-kaggle-vigilante.py$' >/dev/null; then
    log "vigilante MUERTO: relanzando unico"
    setsid ~/.venv-kaggle/bin/python x-kaggle-vigilante.py >> audios/continuo-kaggle/vigilante-x.log 2>&1 < /dev/null &
    sleep 3
  fi
  if ! pgrep -f '^bash x-repush-loop.sh$' >/dev/null; then
    log "repush MUERTO: relanzando unico"
    setsid bash x-repush-loop.sh >> cd-repush.log 2>&1 < /dev/null &
    sleep 3
  fi
  log "loops: $(pgrep -af 'x-kaggle-vigilante.py$|^bash x-repush-loop.sh$' | tr '\n' ';')"
}
markers(){ find audios/continuo-kaggle -name .descargado | wc -l; }
sweep(){
  n=$1; check_loops
  log "BARRIDO $n inicio markers=$(markers)"
  ~/.venv-kaggle/bin/python cm2-download.py > "cm2-download-$n.log" 2>&1; rc=$?
  cp cm2-download.json "cm2-download-$n.json" 2>/dev/null
  log "BARRIDO $n fin rc=$rc markers=$(markers) $(grep -E 'CM2 (ANTES|DESPUES)|CM2_DONE' cm2-download-$n.log | tr '\n' ';')"
  grep -E 'COMPLETE|MOVIDO|SKIP_marker|SKIP_18wav|SKIP_restauracion' "cm2-download-$n.log" | tee -a cm2-watch.log || true
}
wait_until_min(){
  target=$1
  while [ $(( ($(date +%s)-START)/60 )) -lt "$target" ]; do
    sleep 60
    if ! pgrep -f 'x-kaggle-vigilante.py$' >/dev/null || ! pgrep -f '^bash x-repush-loop.sh$' >/dev/null; then check_loops; fi
    log "espera hasta min $target markers=$(markers)"
  done
}
log "CM2_WATCH_RESUME inicio markers=$(markers) barridos 2(rehecho)/3"
sweep 2
wait_until_min 10
sweep 3
check_loops
log "CM2_WATCH fin markers=$(markers)"
