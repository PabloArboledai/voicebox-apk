# ESTADO-CP2 — descarga VOICEBOX solo Kaggle

Fecha: 2026-12-15 16:13–16:48 MST · Workspace: `~/workspace/voicebox-apk` · Destino: `audios/continuo-kaggle/`

## Resultado: 🟢 3 barridos Y4+X28=32 rc=0, 0 descargas CP2, 0 duplicados

- Leído: `ESTADO-CO.md`, `ESTADO-CO2.md` (+ `ESTADO-CP.md` inicio).
  Baseline CO 16:05 MST: wav840, bytes912,947,296, markers31, `.part`0,
  X8R+20Q, Y `fernandocarrerar` QUEUED4/4, vigilante pid18514/repush pid18515.
- Verificado CP2 inicio 16:13 MST (doble lectura idéntica): wav840,
  bytes912,947,296, RIFF840/840, markers31, `.part`0, espera0, cero 0B;
  destinos Y (`fernandocarrerar-voicebox-y-cpu/cpu2/gpu/tpu`) 0 wav sin marker.
- Adaptación `co2-download.py`/`co2-watch.sh` → `cp2-download.py`/`cp2-watch.sh`
  (staging `cp2-staging`, json/logs `cp2-*`, header 16:13 MST; sin restos co2):
  candidatos Y4+X28=32 — `fernandocarrerar` `voicebox-y-cpu/cpu2/gpu/tpu`
  (vigilante X no los cubre) + 7 cuentas X × cpu/cpu2/gpu/tpu.
  Credenciales solo por ruta: X `~/.kaggle/testing-accounts.json`,
  Y `~/.kaggle/kaggle.json`, nunca impresas.
  Validación `py_compile` OK + `bash -n` OK antes de ejecutar.
- Guarda anti-duplicado estricta intacta: descarga SOLO COMPLETE sin marker
  `.descargado` y sin wav previos completos (X ≥18, Y ≥12 jobs/kernel: SKIP
  antes de status/DL); re-chequeo tras status, antes/durante DL (staging) y
  antes de mover; staging + RIFF doble + sha256 staging/final (+manifest si
  aplica), marker solo tras verificar. Sin candidatos COMPLETE descargables,
  no se creó `cp2-staging`.
- Incidencia: primer lanzamiento 16:14 MST cortado por timeout de herramienta
  (180 s) en barrido 1 (21 SKIP + 9 QUEUED registrados, faltaban y-gpu/tpu);
  evidencia preservada en `cp2-download-1-interrumpido-timeout.log`,
  `cp2-watch-interrumpido-timeout.log`,
  `cp2-watch-stdout-interrumpido-timeout.log`. Relanzado desacoplado
  (`setsid`, pid191142) 16:19:13 MST; los 3 barridos completos son los de
  abajo. Sin descargas ni duplicados en el intento interrumpido.
- Vigilante pid18514 / repush pid18515 vivos únicos en arranque, cada barrido
  y cierre 16:46–16:48 MST; no duplicados, no parados, sin relanzamiento
  necesario. Oleadas solo vía repush existente bajo lock; cero push directo
  a Kaggle, cero cómputo en locales de Rubén, solo Kaggle, nada en `/tmp`,
  sin commit/push.

## Barridos (Y4+X28 = 32 candidatos)

| barrido | inicio MST | fin MST | rc | descargas | SKIP_18wav (X cpu/cpu2/tpu) | NO_COMPLETE QUEUED (Y4 + X-gpu7) |
|---|---|---|---|---|---|---|
| 1/3 | 16:19:14 | 16:28:16 | 0 | 0 | 21 | 11 |
| 2/3 | 16:29:16 | 16:36:31 | 0 | 0 | 21 | 11 |
| 3/3 | 16:39:33 | 16:46:12 | 0 | 0 | 21 | 11 |

- Watch completo rc=0, `CP2_WATCH fin` 16:46:13 MST (`cp2-watch.log`,
  `cp2-watch-stdout.log` 8,031 B c/u).
- `fernandocarrerar voicebox-y-{cpu,cpu2,gpu,tpu}` QUEUED 4/4 en los 3 barridos
  (status SDK rc=0, `NO_COMPLETE_sin_DL` 11/32 por barrido en
  `cp2-download-{1,2,3}.json`); los 7 `voicebox-x-gpu` QUEUED en los 3
  barridos; X cpu/cpu2/tpu (21) ya con 18 wav en destino en los 3
  (`SKIP_18wav_ya_en_destino_no_duplicar` 21/32 por barrido).
  Destinos Y al cierre: 0 wav, sin marker. Sin COMPLETE ni MOVIDO en logs.
- Evidencia: `cp2-download.py`, `cp2-watch.sh`, `cp2-watch.log`,
  `cp2-watch-stdout.log`, `cp2-download-{1,2,3}.log/.json`,
  `cp2-download.json`, logs `*-interrumpido-timeout.log`.

## Conteo antes/después (doble lectura final 16:48 MST, idéntica)

| métrica | antes (16:13) | después (16:48) |
|---|---|---|
| wav | 840 | 840 |
| bytes wav | 912,947,296 | 912,947,296 |
| RIFF/WAVE | 840/840 | 840/840 |
| markers `.descargado` | 31 | 31 |
| `.part` | 0 | 0 |
| espera `.espera-descarga` | 0 | 0 |
| wav 0B | 0 | 0 |
| descargas CP2 | — | 0 |
| duplicados | — | 0 |

Sin commit/push GitHub (según tarea). Relevo: próximos COMPLETE entre
Y4 QUEUED (sin vigilante propio: descargar con `cp2-download.py`) y los 7
x-gpu QUEUED; vigilante pid18514/repush pid18515 vivos únicos sin duplicar.
