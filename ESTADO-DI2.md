# DI2 descarga VOICEBOX SOLO KAGGLE — cierre 02:53 MST Dec 16

**Novedad real: NO — cero COMPLETE nuevo descargable en Y4+X28; wav894 sin cambio, cero duplicados.**

- Baseline DH: wav894 en `audios/continuo-kaggle/`, bytes975,584,980, RIFF894/894, markers37, .part0, espera3, X7R+19Q+2C, Y 3C+1Q (gpu QUEUED). Al arranque DI2 02:30 MST vigilante pid2038 / repush pid2983 únicos vivos, no duplicados ni parados; espera observada transitoria 4 (se sumó `pabloalboreda-voicebox-x-cpu2`) y markers34 al barrido 1 por ciclo vigilante/repush en curso (markers consumidos/restaurados por ese ciclo, no por DI2).
- Scripts adaptados de dh2-*: `di2-download.py` / `di2-watch.sh` (watch desacoplado setsid pid10149, 02:30:58–02:53:12 MST, terminó solo, 3 barridos rc=0). Sintaxis verificada (py_compile + bash -n).
- Guarda: barridos Y4+X28=32; descarga SOLO COMPLETE sin marker `.descargado`; anti-duplicado estricta: 18 wav previos o marker → SKIP, nunca re-descargar; SKIP también si wav/marker aparece tras status/antes/durante DL. Timeout DL 3600, `--page-size 200`, staging `di2-staging` reanudable. Marker solo tras RIFF doble + sha256 staging/final + sha256 manifest OK (`manifest_checked>0`, `manifest_sha_ok=True`).
- Barrido 1: 02:31:07–02:32:47 MST rc=0. 21 SKIP_18wav, 3 SKIP_marker (y-cpu, y-cpu2, y-tpu), 8 NO_COMPLETE (y-gpu + X-gpu 7/7 QUEUED). Cero descargas. wav894, bytes975,584,980, markers34, .part0, espera1.
- Barrido 2: 02:41:55–02:42:42 MST rc=0 (inicio min 10). 20 SKIP_18wav, 4 SKIP_marker (y-cpu, y-cpu2, y-tpu, pabloalboreda x-cpu2 — marker restaurado por vigilante entre barridos), 8 NO_COMPLETE (gpu QUEUED 8/8). Cero descargas, cero duplicados. wav894, markers35, espera1.
- Barrido 3: 02:51:48–02:53:11 MST rc=0 (inicio min 20). 20 SKIP_18wav, 4 SKIP_marker, 8 NO_COMPLETE (gpu QUEUED 8/8). Cero descargas, cero duplicados. wav894, markers35, espera1.
- Descargas reales DI2: **0 kernels, +0 wav**. Sin COMPLETE sin marker y sin 18 wav previos en los 3 barridos; los únicos sin descargar son los 8 gpu QUEUED.
- Conteo final verificado doble lectura 02:53 MST Dec 16: wav**894**, bytes**975,584,980**, RIFF**894/894**, markers35, .part0, espera1 (`pabloalboreda-voicebox-x-cpu2/.espera-descarga`, con marker ya presente), cero wav 0B, di2-staging sin archivos residuales.
- Loops únicos vivos sin duplicar ni parar al cierre: vigilante pid2038 / repush pid2983. Oleadas solo vía repush existente bajo lock; cero push directo a Kaggle por DI2.
- Reglas: cero cómputo en locales de Rubén, solo Kaggle, cero audios no-Kaggle, kmap intacto (no tocado), credenciales solo por ruta (`~/.kaggle/testing-accounts.json`, `~/.kaggle/kaggle.json`) nunca valores, nada parado, nada en /tmp. Sin push GitHub (por tarea; coordinador DI).
- Evidencia: `di2-watch.log`, `di2-watch-stdout.log`, `di2-download-{1,2,3}.log/.json`, `di2-download.py`, `di2-watch.sh`.
- Relevo: y-gpu y X-gpu 7/7 siguen QUEUED; descargar próximos COMPLETE X/Y sin marker y sin 18 wav previos (mantener timeout DL 3600 + `--page-size 200` + staging reanudable).
