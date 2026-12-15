# BW2 VOICEBOX SOLO KAGGLE — descarga (03:42–04:11 MST Dec 15)

- Adaptación bv2→bw2 por sed (`bw2-download.py`, `bw2-watch.sh`, `bw2-relaunch-repush.sh` guardado por pgrep), py_compile/bash -n OK; inicios de barrido ~0/11/22 min, staging `bw2-staging/`, verificación RIFF doble lectura, marker solo tras verificar.
- Baseline verificado inicio: wav840, bytes912,947,296, RIFF840/840, markers31, espera0, .part0. Vigilante pid4714 / repush pid4716 únicos vivos todo el ciclo; no duplicados, no parados. Oleadas solo vía repush existente bajo lock, cero push directo a Kaggle.
- Barrido 1 (03:42–03:51 MST, rc=0): 28 X = 9 RUNNING + 19 QUEUED, cero COMPLETE, cero descargas.
- Barrido 2 (03:54–04:03 MST, rc=0): 28 X = 1 COMPLETE + 8 RUNNING + 19 QUEUED. COMPLETE `descargaintelectual/voicebox-x-cpu` ya tenía wav en destino → SKIP anti-duplicado estricto, sin reintentar, sin duplicar.
- Barrido 3 (04:05–04:11 MST, rc=0): 27 status (8 RUNNING + 19 QUEUED) + 1 SKIP por marker existente (`descargaintelectual/voicebox-x-cpu`, marker restaurado por el vigilante entre barridos), cero COMPLETE nuevos, cero descargas.
- Descargas nuevas BW2: 0 (ningún COMPLETE sin wav previos; staging `bw2-staging/` ni se creó).
- Cierre doble lectura 04:11 MST: wav840, bytes912,947,296, RIFF840/840, markers32, .part0, espera1, cero 0B. Vigilante pid4714 / repush pid4716 únicos vivos al cierre.
- Cero cómputo locales Rubén, solo Kaggle, credenciales por ruta (`~/.kaggle/testing-accounts.json`), nunca impresas.
- Evidencia: `bw2-watch.log`, `bw2-watch-out.log`, `bw2-download-1/2/3.log/.json`, `bw2-download.py`, `bw2-watch.sh`.
