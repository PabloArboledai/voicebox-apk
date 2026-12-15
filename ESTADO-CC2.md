# ESTADO-CC2 — descarga VOICEBOX SOLO KAGGLE

- Fecha: 2026-12-15, Ciudad Juárez (MST, UTC-7). Horas de `cc2-watch.log` en MST; horas dentro de `cc2-download-*.log/.json` en UTC (restar 7 h = MST).
- Adaptación: `cb2-download.py`/`cb2-watch.sh` → `cc2-download.py`/`cc2-watch.sh` (staging `cc2-staging`, salidas `cc2-download*`, pids 106060/107099). Añadida verificación sha256 contra `manifest*.json` de staging si existe (jobs[].name/sha256): si no coincide, no se mueve ni se escribe marker. CB2 fue solo X28, sin W, así que CC2 también solo X28.
- Comando: `cd ~/workspace/voicebox-apk && bash cc2-watch.sh`
- Inicio: 2026-12-15 07:22:29 MST (markers=31, wav=840). Fin: 2026-12-15 07:43:20 MST. **CC2_WATCH_RC=0**.
- Nota de ejecución: el exec en primer plano cortó a los 180 s durante la espera entre barridos (barrido 1 ya cerrado rc=0); los barridos 2/3 se reanudaron en background a los min 10/20 desde el inicio, sin repetir el barrido 1. Queda registrado en `cc2-watch.log`.
- Alcance: 3 barridos X28 (7 cuentas × `voicebox-x-cpu/x-tpu/x-cpu2/x-gpu`), solo COMPLETE sin marker `.descargado` y sin wav previos a `audios/continuo-kaggle/`, staging + RIFF doble + sha256 staging/final (y contra manifest si existe), marker solo tras verificar. Guarda anti-duplicado estricta: marker o ≥18 wav ⇒ SKIP antes de status/DL; re-chequeo antes/durante DL y antes de mover, sin reintentar si el vigilante ya puso wav/marker.
- Cero cómputo locales de Rubén, cero audios no-Kaggle, cero push directo a Kaggle, kmap no tocado. Credenciales solo por ruta: `~/.kaggle/testing-accounts.json` (valores nunca impresos).
- Vigilante/repush existentes NO duplicados ni parados (solo lectura en cada barrido): `106060 x-kaggle-vigilante.py`, `107099 bash x-repush-loop.sh` vivos únicos al inicio, en los 3 barridos y al cierre (07:43 MST). Oleadas solo vía ese repush existente bajo su lock `kaggle-testing`.

## Barridos

| Barrido | Inicio MST | Fin MST | rc | Antes (wav/markers/espera) | Después (wav/markers/espera) | Acciones X28 |
|---|---|---|---|---|---|---|
| 1 | 07:22:29 | 07:23:26 | 0 | 840 / 31 / 0 | 840 / 31 / 0 | 21 SKIP_18wav + 7 NO_COMPLETE |
| 2 | 07:32:42 | 07:33:30 | 0 | 840 / 31 / 0 | 840 / 31 / 0 | 21 SKIP_18wav + 7 NO_COMPLETE |
| 3 | 07:42:35 | 07:43:19 | 0 | 840 / 31 / 0 | 840 / 31 / 0 | 21 SKIP_18wav + 7 NO_COMPLETE |

- `bytes_wav=912947296`, `riff_wave=840/840`, `part=0` en los 3 barridos (antes=después en cada uno), igual que el baseline CB.
- Los 7 NO_COMPLETE de cada barrido son los 7 `voicebox-x-gpu` (desintel, descargaintelectual, felipeoctavi0, eduardolicatero, miguelmartinez119, pabloalboreda, descargaintelectual7): status SDK rc=0 `QUEUED {}` en los 3 barridos, sin DL.

## Descargas / duplicados

- **Descargas CC2 nuevas: 0. Duplicados: 0.** Ningún candidato llegó COMPLETE sin marker/wav, así que no hubo `kernels output`, ni MOVIDO, ni marker escrito por CC2. Correcto por anti-duplicado: los 21 x-cpu/x-tpu/x-cpu2 ya tenían 18 wav en destino en cada barrido (SKIP antes de status/DL).
- Sin movimiento ajeno durante CC2: markers 31 y wav 840 constantes todo el ciclo (07:22–07:43 MST).

## Cierre verificado (07:43:49 MST)

- `audios/continuo-kaggle/`: wav=840, bytes_wav=912,947,296, RIFF/WAVE=840/840, markers `.descargado`=31, `.part`=0, `.espera-descarga`=0.
- Vigilante pid106060 y repush pid107099 vivos únicos al cierre.
- Evidencia: `cc2-watch.log`, `cc2-download-{1,2,3}.log`, `cc2-download-{1,2,3}.json`, `cc2-download.py`, `cc2-watch.sh` en `~/workspace/voicebox-apk/`.
- Pendiente real: los 7 `voicebox-x-gpu` siguen QUEUED en Kaggle; cuando pasen a COMPLETE sin marker, el vigilante existente o un próximo barrido los baja sin duplicar. Sin acción local ni push directo desde CC2.
