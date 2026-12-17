# DV2 descarga VOICEBOX SOLO KAGGLE — cierre 18:13 MST Dec 16

- Baseline DU: wav894, X6R+22Q+0C, Y fernandocarrerar 3C+gpu QUEUED. Al adaptar 17:50 MST: wav894, markers37, .part0, espera1; vigilante pid6242 / repush pid6754 únicos vivos, sin duplicar ni parar en todo el ciclo (verificados al cierre, elapsed ~1h23).
- Adaptación du2→dv2 (`dv2-download.py`/`dv2-watch.sh`, py_compile + bash -n OK): timeout DL 3600, `--page-size 200`, staging `dv2-staging` reanudable (no se creó: ningún COMPLETE sin marker/18wav), marker solo tras RIFF doble + sha256 staging/final + sha256 manifest OK, SKIP anti-duplicado si 18 wav/marker previos (y si wav/marker aparece tras status/antes/durante DL).
- 3 barridos Y4+X28=32 espaciados, todos rc=0:
  - 1) 17:50:33–17:52:08 MST: 7 SKIP_marker + 17 SKIP_18wav + 8 NO_COMPLETE (7 X-gpu + Y-gpu QUEUED). ANTES riff_wave 893 transitorio (vigilante escribiendo), DESPUÉS 894/894.
  - 2) 18:01:15–18:02:34 MST: 5 SKIP_marker + 19 SKIP_18wav + 8 NO_COMPLETE (gpu QUEUED).
  - 3) 18:10:47–18:13:17 MST: 5 SKIP_marker + 19 SKIP_18wav + 8 NO_COMPLETE (gpu QUEUED).
- Descargas nuevas: 0. Duplicados: 0. Ningún COMPLETE descargable sin marker/18wav en los 3 barridos; los 24 no-gpu ya estaban en destino y los 8 gpu siguen QUEUED.
- Verificado al cierre (lectura propia 18:13 MST): wav894, bytes_wav975,584,980, RIFF894/894, markers36 (fluctuó 37→38→36 por vigilante/repush), .part0, espera0, cero wav 0B.
- Oleadas solo vía repush existente bajo lock kaggle-testing, cero push directo a Kaggle. Cero cómputo locales Rubén, solo Kaggle, cero audios no-Kaggle, credenciales por ruta (`~/.kaggle/testing-accounts.json`, `~/.kaggle/kaggle.json`) nunca valores, nada en /tmp.
- Evidencia: `dv2-watch.log`, `dv2-download-{1,2,3}.{log,json}`, `dv2-download.json`.
