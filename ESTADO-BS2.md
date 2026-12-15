# ESTADO-BS2 VOICEBOX SOLO KAGGLE — relevo BS2b (2026-12-15 00:23–01:00 MST)

- Alcance: descarga solo COMPLETE X28 sin marker Y sin wav previos a `audios/continuo-kaggle/`, staging `bs2b-staging/`, RIFF doble lectura, anti-duplicado estricto (re-verificación destino/marker antes de cada descarga y antes de mover; el vigilante puede descargar en paralelo). Oleadas solo vía repush existente bajo lock; cero push directo BS2b. Cero cómputo locales Rubén, solo Kaggle, cero audios no-Kaggle, kmap intacto (no tocado), credenciales solo por ruta `~/.kaggle/testing-accounts.json` nunca valores, nada parado.
- Baseline BR cierre 23:56 MST Dec14: wav840, bytes912,947,296, RIFF840/840, markers31, espera3, X10R+15Q+3C, .part0.

## Relevo y loops (corrección con evidencia)
- BS2 original: barrido 1 00:06–00:15 MST rc=0 (COMPLETE desintel x-cpu + miguelmartinez119 x-cpu2, ambos 18 wav previos sin marker → SKIP anti-duplicado; markers existían para miguelmartinez119/pabloalboreda x-tpu y descargaintelectual7 x-cpu2). Repush viejo oleada 3 fence156 00:11 MST PUSH miguelmartinez119 x-tpu v5, pabloalboreda x-tpu v7, descargaintelectual7 x-cpu2 v5; espera3→2.
- Vigilante log 00:21 MST (07:21 UTC): DL miguelmartinez119 voicebox-x-cpu2 rc=1 en 758.2 s, `Connection aborted / RemoteDisconnected`. Verificado anti-duplicado: NO entró wav ni marker nuevo — destino sigue con 18 wav previos, sin `.descargado`, con `.espera-descarga`; totales wav840/bytes912,947,296/markers31 intactos.
- Tras restart: vigilante único vivo pid3100 (wrapper pid3096, CICLO 0 00:23 MST). Repush pid3142 NO estaba vivo: murió al instante por cwd — `~/bs-repush.log` = `bash: x-repush-loop.sh: No such file or directory` (el `cd` quedó dentro del `&&` en background). Relanzado único sin duplicar 00:26 MST: repush pid9200 (`bs2b-relaunch-repush.sh`, match exacto anti auto-detección pgrep), log `bs-repush.log`. Vigilante no duplicado ni parado.

## Barridos BS2b (rc=0 los 3, cero descargas)
- Adaptación `bs2-download.py`/`bs2-watch.sh` → `bs2b-download.py`/`bs2b-watch.sh`, grep sin residuos `bs2`/`BS2`, `py_compile`/`bash -n` OK. Ventana 00:27–00:59 MST, inicios 0/14/28 min. `bs2b-staging/` no se creó: ningún COMPLETE elegible sin wav previo.
- Barrido 1 00:27–00:40 MST rc=0: X8R+18Q+2C. COMPLETE desintel x-cpu, miguelmartinez119 x-cpu2; 18 wav previos c/u sin marker → SKIP anti-duplicado. ANTES=DESPUÉS wav840 bytes912,947,296 RIFF840/840 markers31 .part0 espera2.
- Barrido 2 00:42–00:45 MST rc=0: X8R+18Q+2C, mismos 2 COMPLETE → SKIP. Totales idénticos.
- Barrido 3 00:55–00:59 MST rc=0: X7R+18Q+3C. COMPLETE desintel x-cpu, miguelmartinez119 x-cpu2 y descargaintelectual x-cpu2 (nuevo COMPLETE); los 3 con 18 wav previos sin marker → SKIP anti-duplicado, cero DL. Totales idénticos.
- En paralelo el vigilante pid3100 registró DL timeout 900 s de desintel x-cpu (00:38 MST) y miguelmartinez119 x-cpu2 (00:39 MST), CICLO 1 00:57 MST; sin cambio en wav/bytes/markers/espera.

## Oleadas repush (solo loop existente bajo lock)
- Oleada 1 fence157 00:26 MST: `PUSH_DONE 28`, sin PUSH nuevos (2 COMPLETE en SKIP complete-sin-descargar, vigilante primero).
- Oleada 2 fence158 00:54 MST: `PUSH_DONE 28`, sin PUSH nuevos (mismos 2 COMPLETE SKIP).
- Cero push directo BS2b.

## Cierre verificado 00:59 MST
- Doble lectura independiente idéntica: wav840, bytes912,947,296, RIFF840/840, markers31, .part0, espera2, cero wav 0B.
- `.espera-descarga` (2): desintel-voicebox-x-cpu, miguelmartinez119-voicebox-x-cpu2 (18 wav c/u ya en destino, sin marker). descargaintelectual x-cpu2 COMPLETE sin marker ni espera, 18 wav previos.
- Loops únicos vivos al cierre: vigilante pid3100 (wrapper3096), repush pid9200. No duplicados, nada parado.

## Novedad real
- 🟡 SÍ en estado Kaggle vs baseline BR (X10R+15Q+3C → X7R+18Q+3C al barrido 3; espera3→2; COMPLETE actuales desintel x-cpu, miguelmartinez119 x-cpu2, descargaintelectual x-cpu2; repush reparado y 2 oleadas sin PUSH); NO en audios: wav/bytes/RIFF/markers/.part idénticos a baseline, cero descargas nuevas por anti-duplicado (wav previos en todos los COMPLETE).
- Evidencia: `bs2b-watch.log`, `bs2b-download-{1,2,3}.log`/`.json`, `bs2b-download.py`, `bs2b-watch.sh`, `bs2b-relaunch-repush.sh`, `bs-repush.log`, `audios/continuo-kaggle/vigilante-x.log`, `~/bs-repush.log` (error cwd del pid3142).
