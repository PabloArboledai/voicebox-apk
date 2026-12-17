# EA2 descarga VOICEBOX SOLO KAGGLE — cierre 23:43 MST Dec 16

- Adaptación dz2→ea2 por sed (`dz2-download.py`→`ea2-download.py`, `dz2-watch.sh`→`ea2-watch.sh`, DZ2→EA2), `py_compile` OK, `bash -n` OK, sin restos dz2/DZ2 en los ea2-*.
- Baseline DZ dado: wav894, RIFF894/894, bytes975584980, markers35, .part0, espera1, X1R+27Q, Y 3C+gpu QUEUED. Al arranque EA2 (23:18 MST) markers=36 y espera=1 (marker extra aparecido tras el baseline, sin tocarlo).
- Loops únicos vivos todo el EA2, sin duplicar ni parar: vigilante pid2526 (`~/.venv-kaggle/bin/python x-kaggle-vigilante.py`), repush pid3360 (`bash x-repush-loop.sh`); verificados al inicio, en cada barrido y al cierre 23:43 MST. Oleadas solo vía repush existente bajo lock kaggle-testing, cero push directo Kaggle, kmap solo lectura sin tocar.
- 3 barridos Y4+X28=32, espaciados ~10 min, todos rc=0:
  - Barrido 1 23:18:51–23:19:48 MST rc=0: SKIP_marker 5, SKIP_18wav 19, NO_COMPLETE 8 (Y-gpu + 7 X-gpu QUEUED). Descargas 0, duplicados 0.
  - Barrido 2 23:28:58–23:29:38 MST rc=0: SKIP_marker 5, SKIP_18wav 19, NO_COMPLETE 8 (Y-gpu + 7 X-gpu QUEUED). Descargas 0, duplicados 0.
  - Barrido 3 23:40:23–23:42:11 MST rc=0: SKIP_marker 4, SKIP_18wav 20, NO_COMPLETE 8 (Y-gpu + 7 X-gpu QUEUED). Descargas 0, duplicados 0.
- Sin COMPLETE nuevos descargables: ningún MOVIDO ni DL; la guarda anti-duplicado SKIP 18wav/marker y la guarda anti-reintento si marker ya en destino quedaron activas en ea2-download.py (staging ea2-staging + RIFF doble + sha256 manifest listos, sin uso por falta de COMPLETE nuevo).
- Transición observada entre barridos 2 y 3 (23:34–23:35 MST, por los loops vivos, no por EA2): markers 36→35, espera 1→0; desintel voicebox-x-cpu pasó de SKIP_marker a SKIP_18wav. Sin cambio de wav/bytes.
- Verificado al cierre: wav894, bytes975584980, RIFF894/894, markers35, .part0, espera0, cero wav 0B.
- Evidencia: ea2-watch.log, ea2-download-{1,2,3}.log/.json, ea2-download.json en ~/workspace/voicebox-apk.
- Cero cómputo locales Rubén, solo Kaggle, credenciales por ruta nunca valores, nada en /tmp, cero audios no-Kaggle.
