# DW2 descarga VOICEBOX SOLO KAGGLE — cierre 18:45 MST Dec 16

- Baseline DV: wav894 en `audios/continuo-kaggle`, X4R+22Q+2C, Y 3C+gpu QUEUED. Al adaptar 18:22 MST: wav894, markers36, .part0, espera1; vigilante pid6242 / repush pid6754 únicos vivos, sin duplicar ni parar en todo el ciclo (verificados al cierre, elapsed ~1h55).
- Adaptación dv2→dw2 (`dw2-download.py`/`dw2-watch.sh`, py_compile + bash -n OK): timeout DL 3600, `--page-size 200`, staging `dw2-staging` reanudable (no se creó: ningún COMPLETE sin marker/18wav), marker solo tras RIFF doble + sha256 staging/final + sha256 manifest OK, SKIP anti-duplicado si 18 wav/marker previos (y si wav/marker aparece tras status/antes/durante DL).
- 3 barridos Y4+X28=32 espaciados, todos rc=0:
  - 1) 18:22:49–18:25:13 MST: 5 SKIP_marker + 19 SKIP_18wav + 8 NO_COMPLETE (7 X-gpu + Y-gpu QUEUED). ANTES/DESPUÉS wav894, RIFF894/894.
  - 2) 18:33:33–18:35:38 MST: 5 SKIP_marker + 19 SKIP_18wav + 8 NO_COMPLETE (gpu QUEUED). DESPUÉS riff_wave 893 transitorio (vigilante escribiendo), wav894.
  - 3) 18:42:53–18:45:20 MST: 6 SKIP_marker + 18 SKIP_18wav + 8 NO_COMPLETE (gpu QUEUED). ANTES/DESPUÉS wav894, RIFF894/894.
- Descargas nuevas: 0. Duplicados: 0. Ningún COMPLETE descargable sin marker/18wav en los 3 barridos; los 24 no-gpu ya estaban en destino y los 8 gpu siguen QUEUED.
- Verificado al cierre (lectura propia 18:45 MST): wav894, bytes_wav975,584,980, RIFF894/894, markers36 (fluctuó 36→37→36 por vigilante/repush), .part0, espera0, cero wav 0B.
- Oleadas solo vía repush existente bajo lock, cero push directo a Kaggle. Cero cómputo locales Rubén, solo Kaggle, cero audios no-Kaggle, credenciales por ruta (`~/.kaggle/testing-accounts.json`, `~/.kaggle/kaggle.json`) nunca valores, nada en /tmp. No git push.
- Evidencia: `dw2-watch.log`, `dw2-watch-stdout.log`, `dw2-download-{1,2,3}.{log,json}`, `dw2-download.json`.
