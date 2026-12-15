# BY2 VOICEBOX SOLO KAGGLE — descarga 04:54–05:18 MST Dec 15, rc=0

Adaptado de `bx2-download.py`/`bx2-watch.sh` a `by2-download.py`/`by2-watch.sh` (staging `by2-staging/`). Solo descarga COMPLETE sin marker a `audios/continuo-kaggle/` con staging+RIFF doble lectura+sha256 antes/después de mover y marker solo tras verificar; guarda anti-duplicado: si wav/marker ya existe SKIP, re-verificación antes de DL/mover, no reintentar si el vigilante ya puso marker/wav durante la DL. Oleadas solo vía repush existente bajo lock, cero push directo, cero cómputo en locales de Rubén, credenciales solo por ruta (`~/.kaggle/testing-accounts.json`), nunca impresas.

- Baseline BX: wav840, bytes912,947,296, RIFF840/840, markers31, .part0, espera0.
- Vigilante pid4554 / repush pid5329 vivos al inicio (04:54 MST), en cada barrido y al cierre (05:19 MST, elapsed 58:45/58:26); no duplicados ni parados, solo lectura.
- Barrido 1 04:54–04:59 MST rc=0: X28 = 0C/11R/17Q, 28 NO_COMPLETE_sin_DL, 0 descargas.
- Barrido 2 05:04–05:11 MST rc=0: X28 = 0C/11R/17Q, 28 NO_COMPLETE_sin_DL, 0 descargas.
- Barrido 3 05:14–05:18 MST rc=0: X28 = 0C/11R/17Q, 28 NO_COMPLETE_sin_DL, 0 descargas.
- Descargas nuevas: 0 (ningún COMPLETE sin marker; sin duplicados ni SKIP por marker en X, los 28 X siguen sin marker).
- Conteo final verificado 05:19 MST: wav840, bytes912,947,296, RIFF840/840, markers31, .part0, espera0, cero 0B — sin cambio vs baseline.
- Evidencia: `by2-watch.log`, `by2-download-{1,2,3}.log/.json`, `by2-download.json`. Watch rc=0.
