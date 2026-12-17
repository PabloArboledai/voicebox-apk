# EC2 descarga VOICEBOX SOLO KAGGLE — cierre 00:23 MST Dec 17

- Adaptación eb2→ec2 por sed (`eb2-download.py`→`ec2-download.py`, `eb2-watch.sh`→`ec2-watch.sh`, EB2→EC2), cabeceras actualizadas a baseline EB/pids vigentes, `py_compile` OK, `bash -n` OK, sin restos eb2/EB2 en los ec2-*.
- Baseline EB dado y verificado al arranque (00:07–00:10 MST): wav894 en `audios/continuo-kaggle`, RIFF894/894, bytes975584980, markers35, .part0, espera0, cero wav 0B, X14R+14Q+0C, Y 3C+gpu QUEUED.
- Loops únicos vivos todo el EC2, sin duplicar ni parar: vigilante pid2526 (`~/.venv-kaggle/bin/python x-kaggle-vigilante.py`), repush pid3360 (`bash x-repush-loop.sh`); verificados al inicio, en cada barrido/espera y al cierre 00:23 MST (no hizo falta relanzar setsid). Oleadas solo vía repush existente bajo lock kaggle-testing, cero push directo Kaggle, kmap intacto (solo lectura, sin tocar).
- 3 barridos Y4+X28=32, ciclo corto con inicios 0/5/10 min, todos rc=0:
  - Barrido 1 00:10:50–00:12:46 MST rc=0: SKIP_marker 4, SKIP_18wav 20, NO_COMPLETE 8 (Y-gpu + 7 X-gpu QUEUED). Descargas 0, duplicados 0.
  - Barrido 2 00:16:47–00:18:40 MST rc=0: SKIP_marker 4, SKIP_18wav 20, NO_COMPLETE 8 (Y-gpu + 7 X-gpu QUEUED). Descargas 0, duplicados 0.
  - Barrido 3 00:21:41–00:23:23 MST rc=0: SKIP_marker 4, SKIP_18wav 20, NO_COMPLETE 8 (Y-gpu + 7 X-gpu QUEUED). Descargas 0, duplicados 0.
- Sin COMPLETE nuevos descargables: ningún MOVIDO ni DL (sin `ec2-staging`, no hizo falta); la guarda anti-duplicado SKIP 18wav/marker y la guarda anti-reintento si marker ya en destino quedaron activas en ec2-download.py (staging ec2-staging + RIFF doble + sha256 manifest listos, sin uso por falta de COMPLETE nuevo).
- Verificado al cierre: wav894, bytes975584980, RIFF894/894, markers35, .part0, espera0, cero wav 0B.
- Evidencia: ec2-watch.log, ec2-download-{1,2,3}.log/.json, ec2-download.json en ~/workspace/voicebox-apk.
- Cero cómputo locales Rubén, solo Kaggle, credenciales por ruta nunca valores, nada de trabajo en /tmp, cero audios no-Kaggle.
