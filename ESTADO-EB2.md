# EB2 descarga VOICEBOX SOLO KAGGLE — cierre 00:01 MST Dec 17

- Adaptación ea2→eb2 por sed (`ea2-download.py`→`eb2-download.py`, `ea2-watch.sh`→`eb2-watch.sh`, EA2→EB2), cabeceras actualizadas a baseline EA/pids vigentes, `py_compile` OK, `bash -n` OK, sin restos ea2/EA2 en los eb2-*.
- Baseline EA dado y verificado al arranque (23:48 MST): wav894 en `audios/continuo-kaggle`, RIFF894/894, bytes975584980, markers35, .part0, espera0, X12R+15Q+1C, Y 3C+gpu QUEUED.
- Loops únicos vivos todo el EB2, sin duplicar ni parar: vigilante pid2526 (`~/.venv-kaggle/bin/python x-kaggle-vigilante.py`), repush pid3360 (`bash x-repush-loop.sh`); verificados al inicio, en cada barrido y al cierre 00:01 MST. Oleadas solo vía repush existente bajo lock kaggle-testing, cero push directo Kaggle, kmap intacto (solo lectura, sin tocar).
- 3 barridos Y4+X28=32, ciclo corto con inicios 0/5/10 min, todos rc=0:
  - Barrido 1 23:48:57–23:50:09 MST rc=0: SKIP_marker 4, SKIP_18wav 20, NO_COMPLETE 8 (Y-gpu + 7 X-gpu QUEUED). Descargas 0, duplicados 0.
  - Barrido 2 23:54:20–23:56:28 MST rc=0: SKIP_marker 4, SKIP_18wav 20, NO_COMPLETE 8 (Y-gpu + 7 X-gpu QUEUED). Descargas 0, duplicados 0.
  - Barrido 3 23:59:39–00:01:26 MST rc=0: SKIP_marker 4, SKIP_18wav 20, NO_COMPLETE 8 (Y-gpu + 7 X-gpu QUEUED). Descargas 0, duplicados 0.
- Sin COMPLETE nuevos descargables: ningún MOVIDO ni DL (sin `eb2-staging`, no hizo falta); la guarda anti-duplicado SKIP 18wav/marker y la guarda anti-reintento si marker ya en destino quedaron activas en eb2-download.py (staging eb2-staging + RIFF doble + sha256 manifest listos, sin uso por falta de COMPLETE nuevo).
- Verificado al cierre: wav894, bytes975584980, RIFF894/894, markers35, .part0, espera0, cero wav 0B.
- Evidencia: eb2-watch.log, eb2-download-{1,2,3}.log/.json, eb2-download.json en ~/workspace/voicebox-apk.
- Cero cómputo locales Rubén, solo Kaggle, credenciales por ruta nunca valores, nada de trabajo en /tmp, cero audios no-Kaggle.
