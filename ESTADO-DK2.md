# DK2 descarga VOICEBOX SOLO KAGGLE — cierre 03:51 MST Dec 16

**Novedad real: NO audios nuevos — cero COMPLETE descargable sin marker/18wav en Y4+X28 en los 3 barridos; wav894 sin cambio, cero descargas, cero duplicados. Los únicos sin descargar son los 8 gpu QUEUED (y-gpu + X-gpu 7/7).**

- Baseline tarea: wav894, markers34, espera1. Al arranque DK2 03:26 MST verificado en vivo: wav894, bytes975,584,980, markers35 (ciclo vigilante/repush), .part0, espera1, vigilante pid2038 / repush pid2983 únicos vivos verificados por pgrep, no duplicados ni parados en todo el ciclo.
- Scripts adaptados de dj2-*: `dk2-download.py` / `dk2-watch.sh` vía sed `dj->dk`, `DJ->DK` (diff contra la transformación limpio en ambos). Sintaxis verificada (py_compile + bash -n OK). Watch desacoplado setsid pid138675, 03:26:27–03:48:27 MST, terminó solo, 3 barridos rc=0.
- Guarda: barridos Y4+X28=32; descarga SOLO COMPLETE sin marker `.descargado`; anti-duplicado estricta: 18 wav previos o marker → SKIP, nunca re-descargar; SKIP también si wav/marker aparece tras status/antes/durante DL. Timeout DL 3600, `--page-size 200`, staging `dk2-staging` reanudable. Marker solo tras RIFF doble + sha256 staging/final + sha256 manifest OK (`manifest_checked>0`, `manifest_sha_ok=True`).
- Barrido 1: 03:26:31–03:28:00 MST rc=0. 20 SKIP_18wav, 4 SKIP_marker (y-cpu, y-cpu2, y-tpu, felipeoctavi0 x-cpu), 8 NO_COMPLETE (y-gpu + X-gpu 7/7 QUEUED). Cero descargas. wav894, bytes975,584,980, RIFF894/894, markers35, .part0, espera1.
- Barrido 2: 03:37:10–03:38:16 MST rc=0 (inicio min 10). 20 SKIP_18wav, 4 SKIP_marker (los mismos), 8 NO_COMPLETE (gpu QUEUED 8/8). Cero descargas, cero duplicados. wav894, markers35, espera1.
- Barrido 3: 03:47:23–03:48:26 MST rc=0 (inicio min 20). 21 SKIP_18wav, 3 SKIP_marker (y-cpu, y-cpu2, y-tpu; felipeoctavi0 x-cpu pasó a SKIP_18wav en ciclo vigilante: markers35→34, espera1→0 entre barridos 2 y 3), 8 NO_COMPLETE (gpu QUEUED 8/8). Cero descargas, cero duplicados. wav894, markers34, espera0.
- Descargas reales DK2: **0 kernels, +0 wav**. Sin COMPLETE sin marker y sin 18 wav previos en los 3 barridos.
- Conteo final verificado doble lectura 03:50:23 y 03:51:08 MST Dec 16: wav**894**, bytes**975,584,980**, RIFF**894/894** (barrido 3), markers34, .part0, espera0, cero wav 0B, dk2-staging sin crear (sin DL, sin residuales).
- Loops únicos vivos sin duplicar ni parar al cierre: vigilante pid2038 / repush pid2983. Oleadas solo vía repush existente bajo lock kaggle-testing; cero push directo a Kaggle por DK2.
- Reglas: cero cómputo en locales de Rubén, solo Kaggle, cero audios no-Kaggle, kmap intacto (no tocado), credenciales solo por ruta (`~/.kaggle/testing-accounts.json`, `~/.kaggle/kaggle.json`) nunca valores, nada parado, nada en /tmp. Sin push GitHub (por tarea; coordinador DK).
- Evidencia: `dk2-watch.log`, `dk2-watch-stdout.log`, `dk2-download-{1,2,3}.log/.json`, `dk2-download.py`, `dk2-watch.sh`.
- Relevo: y-gpu y X-gpu 7/7 siguen QUEUED; descargar próximos COMPLETE X/Y sin marker y sin 18 wav previos (mantener timeout DL 3600 + `--page-size 200` + staging reanudable + marker solo tras RIFF+sha256).
