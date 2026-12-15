# ESTADO-CF2 — descarga VOICEBOX SOLO KAGGLE (CF2)

- Fecha: 2026-12-15, Ciudad Juárez (MST, UTC-7). Horas de `cf2-watch.log` en MST; horas dentro de `cf2-download-*.log/.json` en UTC (restar 7 h = MST).
- Baseline CE (cierre 08:44 MST): wav840, markers32, .part0, espera2, X1C+16R+11Q. Al arrancar CF2 (08:46 MST, lectura propia): wav840, markers33, .part0, espera2 — el +1 marker es movimiento del vigilante existente entre el cierre CE y CF2, no de CF2.
- Adaptación: `ce2-download.py`/`ce2-watch.sh` → `cf2-download.py`/`cf2-watch.sh` (renombre CE2→CF2/ce2→cf2: staging `cf2-staging`, salidas `cf2-download*`/`cf2-watch*`; verificado con `diff`, `py_compile rc=0`, `bash -n rc=0`) + en `cf2-watch.sh` relanzamiento único solo si vigilante/repush muertos (re-chequeo pgrep exacto antes de lanzar; no hizo falta: vivos todo el ciclo). Solo X28.
- Comando: `cd ~/workspace/voicebox-apk && bash cf2-watch.sh` — **cf2_watch_rc=0**.
- Inicio: 2026-12-15 08:47:03 MST. Fin: 2026-12-15 09:07:50 MST. **3 barridos rc=0**.
- Alcance: 3 barridos X28 (7 cuentas × `voicebox-x-cpu/x-tpu/x-cpu2/x-gpu`), solo COMPLETE sin marker `.descargado` y sin 18 wav previos en `audios/continuo-kaggle/`, staging + RIFF doble + sha256 staging/final (y contra manifest si existe), marker solo tras verificar. Guarda anti-duplicado estricta: marker o ≥18 wav ⇒ SKIP antes de status/DL; si ya hay wav/marker en destino SKIP, sin reintentar contra el vigilante (re-chequeo antes/durante DL y antes de mover).
- Cero cómputo locales de Rubén, cero audios no-Kaggle, cero push directo a Kaggle, nada parado, nada de trabajo en `/tmp`. Credenciales solo por ruta: `~/.kaggle/testing-accounts.json` (valores nunca impresos).
- Vigilante/repush existentes NO duplicados ni parados: `365245 x-kaggle-vigilante.py`, `365846 bash x-repush-loop.sh` vivos únicos al inicio, en los 3 barridos y al cierre (09:08 MST, conteo pgrep exacto 1 y 1). Oleadas solo vía ese repush existente bajo su lock.

## Barridos

| Barrido | Inicio MST | Fin MST | rc | Antes (wav/markers/espera) | Después (wav/markers/espera) | Acciones X28 |
|---|---|---|---|---|---|---|
| 1 | 08:47:03 | 08:48:09 | 0 | 840 / 33 / 2 | 840 / 33 / 2 | 19 SKIP_18wav + 2 SKIP_marker + 7 NO_COMPLETE |
| 2 | 08:57:10 | 08:58:12 | 0 | 840 / 33 / 2 | 840 / 33 / 2 | 19 SKIP_18wav + 2 SKIP_marker + 7 NO_COMPLETE |
| 3 | 09:07:14 | 09:07:50 | 0 | 840 / 31 / 0 | 840 / 31 / 0 | 21 SKIP_18wav + 7 NO_COMPLETE |

- `bytes_wav=912947296`, `riff_wave=840/840`, `part=0` en los 3 barridos (antes=después en cada uno: CF2 no movió nada).
- Los 7 NO_COMPLETE de cada barrido son los 7 `voicebox-x-gpu` (desintel, descargaintelectual, felipeoctavi0, eduardolicatero, miguelmartinez119, pabloalboreda, descargaintelectual7): status SDK rc=0 `QUEUED {}` en los 3 barridos, sin DL.
- Los 2 SKIP_marker de los barridos 1–2 fueron `eduardolicatero voicebox-x-cpu` y `eduardolicatero voicebox-x-tpu` (las 2 `.espera-descarga` del baseline).
- Movimiento ajeno entre barridos (vigilante/repush existentes, no CF2): markers 33→31 y espera 2→0 entre el barrido 2 y el 3 (detectado en la espera 08:59→09:00 MST); en el barrido 3 esos destinos ya dieron SKIP_18wav. CF2 hizo SKIP anti-duplicado en todos y no tocó markers/esperas.

## Descargas / duplicados

- **Descargas CF2 nuevas: 0. Duplicados: 0.** Ningún candidato llegó COMPLETE sin marker/wav, así que no hubo `kernels output`, ni `cf2-staging` creado, ni MOVIDO, ni marker escrito por CF2. Correcto por anti-duplicado: los 21 x-cpu/x-tpu/x-cpu2 ya tenían 18 wav (o marker) en destino en cada barrido (SKIP antes de status/DL).

## Cierre verificado (09:08 MST)

- `audios/continuo-kaggle/`: **wav final=840**, bytes_wav=912,947,296, RIFF/WAVE=840/840, markers `.descargado`=31, `.part`=0, `.espera-descarga`=0.
- Vigilante pid365245 y repush pid365846 vivos únicos al cierre; sin relanzamiento (nunca murieron).
- Evidencia: `cf2-watch.log`, `cf2-watch-stdout.log`, `cf2-download-{1,2,3}.log`, `cf2-download-{1,2,3}.json`, `cf2-download.py`, `cf2-watch.sh` en `~/workspace/voicebox-apk/`.
- Pendiente real: los 7 `voicebox-x-gpu` siguen QUEUED en Kaggle; cuando pasen a COMPLETE sin marker/wav, el vigilante existente o un próximo barrido los baja sin duplicar. Sin acción local ni push directo desde CF2.
