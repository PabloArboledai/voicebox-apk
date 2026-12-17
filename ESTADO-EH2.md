# EH2 descarga VOICEBOX SOLO KAGGLE — cierre 02:23 MST Dec 17

- Adaptación eg2-download.py/eg2-watch.sh → eh2-download.py/eh2-watch.sh (sed EG2→EH2/eg2→eh2, staging eh2-staging, baseline EG y pids actualizados en docstring/comentario; py_compile + bash -n OK, cero residual eg2). Ejecutado directo con la autorización permanente de Rubén (9 dic).
- Baseline EG: wav 894, RIFF 894/894, bytes 975,584,980, markers 35, X15R, Y 3C+gpu QUEUED, .part 0, espera 0. Vigilante pid4929 / repush pid4990 únicos vivos todo el ciclo, nada parado ni duplicado.
- 3 barridos Y4+X28=32 candidatos, watch rc=0 (02:04:48–02:23:22 MST, eh2-watch.log):
  - Barrido 1: 02:04:55–02:09:15 MST rc=0 (eh2-download-1.log/.json)
  - Barrido 2: 02:10:22–02:17:04 MST rc=0 (eh2-download-2.log/.json)
  - Barrido 3: 02:17:06–02:23:21 MST rc=0 (eh2-download-3.log/.json)
- Por barrido idéntico: 24 SKIP anti-duplicado (4 SKIP_marker: y-cpu/y-cpu2/y-tpu + felipeoctavi0 x-cpu2; 20 SKIP_18wav), 8 gpu (7 x-gpu + y-gpu) sin COMPLETE verificable: STATUS error egress RemoteDisconnected en los 3 barridos (baseline: QUEUED), cero MOVIDO/descargas, cero duplicados. Guarda anti-reintento, staging+RIFF+sha intactas en el código (sin uso: ningún COMPLETE nuevo que descargar).
- Conteo final verificado lectura propia 02:23 MST: wav 894, bytes 975,584,980, RIFF 894/894, markers 35, .part 0, espera 0, cero wav 0B. Sin cambio vs baseline EG.
- Oleadas solo vía repush existente bajo lock, cero push directo Kaggle. Cero cómputo en locales de Rubén, solo Kaggle, cero audios no-Kaggle, kmap intacto (solo lectura, sin tocar), credenciales solo por ruta nunca valores, nada en /tmp.
