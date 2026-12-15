#!/bin/bash
# CN2 reanudacion tras reinicio de servicio ~15:05-15:08 MST que mato vigilante/repush/watch a mitad barrido2 (log conservado cn2-download-2-interrumpido.log). Relanza loops unicos solo si muertos con re-chequeo pgrep exacto; rehace barrido2, espera 10min, barrido3. Cero push directo, oleadas solo repush bajo lock.
export TZ=America/Ciudad_Juarez
cd ~/workspace/voicebox-apk || exit 1
START=$(date +%s)
log(){ echo "$(TZ=America/Ciudad_Juarez date '+%F %T %Z') $* elapsed=$(( ($(date +%s)-START)/60 ))min" | tee -a cn2-watch.log; }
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
  log "BARRIDO $n (resume) inicio markers=$(markers)"
  ~/.venv-kaggle/bin/python cn2-download.py > "cn2-download-$n.log" 2>&1; rc=$?
  cp cn2-download.json "cn2-download-$n.json" 2>/dev/null
  log "BARRIDO $n (resume) fin rc=$rc markers=$(markers) $(grep -E 'CN2 (ANTES|DESPUES)|CN2_DONE' cn2-download-$n.log | tr '\n' ';')"
  grep -E 'COMPLETE|MOVIDO|SKIP_marker|SKIP_18wav|SKIP_12wav|SKIP_restauracion' "cn2-download-$n.log" | tee -a cn2-watch.log || true
}
log "CN2_WATCH_RESUME inicio markers=$(markers) barrido2 rehecho + barrido3 tras 10min"
sweep 2
while [ $(( ($(date +%s)-START)/60 )) -lt 20 ]; do
  sleep 60
  if ! pgrep -f 'x-kaggle-vigilante.py$' >/dev/null || ! pgrep -f '^bash x-repush-loop.sh$' >/dev/null; then check_loops; fi
  log "espera resume hasta min 20 markers=$(markers)"
done
sweep 3
check_loops
log "CN2_WATCH_RESUME fin markers=$(markers)"
