# BZ2 VOICEBOX SOLO KAGGLE — descarga 05:38–06:08 MST Dec 15, rc=0

Adaptado de `by2-download.py`/`by2-watch.sh` a `bz2-download.py`/`bz2-watch.sh` (staging `bz2-staging/`). Solo descarga COMPLETE sin marker a `audios/continuo-kaggle/` con staging+RIFF doble lectura+sha256 antes/después de mover y marker solo tras verificar; guarda anti-duplicado estricta: SKIP si wav previos/marker, re-verificación antes de DL/mover, no reintentar DL si el vigilante ya bajó (marker/wav apareció durante DL). Oleadas solo vía repush existente bajo lock, cero push directo a Kaggle, cero cómputo en locales de Rubén, cero audios no-Kaggle, kmap intacto, credenciales solo por ruta (`~/.kaggle/testing-accounts.json`), nunca valores.

- Baseline BY verificado 05:33 MST: wav840, bytes912,947,296, RIFF840/840, markers31, .part0, espera0, cero 0B.
- Vigilante pid4554 / repush pid5329 únicos vivos al inicio, en cada barrido y al cierre (06:10 MST, elapsed 01:50:10/01:49:51); no duplicados ni parados, solo lectura.
- Nota: primer intento 05:34 MST interrumpido por timeout de herramienta (180 s) sin ninguna DL (0 DL/MOVIDO, markers31); logs conservados como `bz2-*-interrumpido-timeout.log` y watch relanzado completo en background 05:38 MST.
- Barrido 1 05:38–05:49 MST rc=0: X28 = 0C/16R/12Q, 28 NO_COMPLETE_sin_DL, 0 descargas.
- Barrido 2 05:49–05:59 MST rc=0: X28 = 0C/16R/12Q, 28 NO_COMPLETE_sin_DL, 0 descargas.
- Barrido 3 05:59–06:08 MST rc=0: X28 = 0C/17R/11Q, 28 NO_COMPLETE_sin_DL, 0 descargas.
- Descargas nuevas: 0 (ningún COMPLETE sin marker; sin duplicados ni SKIP por marker/wav en X, los 28 X siguen sin marker). Novedad vs BY: X RUNNING subió 11→16→17 (oleada repush), QUEUED 17→12→11.
- Conteo final verificado 06:10 MST: wav840, bytes912,947,296, RIFF840/840, markers31, .part0, espera0, cero 0B — sin cambio vs baseline.
- Evidencia: `bz2-watch.log`, `bz2-download-{1,2,3}.log/.json`, `bz2-download.json`. Watch rc=0.
