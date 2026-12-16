# ESTADO-CQ2 — descarga VOICEBOX solo Kaggle

Fecha: 2026-12-15 16:55–17:26 MST · Workspace: `~/workspace/voicebox-apk` · Destino: `audios/continuo-kaggle/`

## Resultado: 🟢 3 barridos Y4+X28=32 rc=0, 0 descargas CQ2, 0 duplicados

- Leído: `ESTADO-CQ.md`, `ESTADO-CP.md`, `ESTADO-CP2.md`, `cp2-download.py`,
  `cp2-watch.sh`. Baseline CP: wav840, markers31, `.part`0, X9R+19Q+0C,
  Y `fernandocarrerar` QUEUED4/4, vigilante pid18514/repush pid18515.
- Verificado CQ2 inicio 16:55 MST (doble lectura idéntica): wav840,
  bytes912,947,296, markers31, `.part`0, espera0, cero 0B;
  destinos Y (`fernandocarrerar-voicebox-y-cpu/cpu2/gpu/tpu`) 0 wav sin marker;
  vigilante pid18514/repush pid18515 únicos vivos.
- Adaptación `cp2-download.py`/`cp2-watch.sh` → `cq2-download.py`/`cq2-watch.sh`
  (staging `cq2-staging`, json/logs `cq2-*`, header 16:55 MST baseline CP,
  sin restos cp2/co2): candidatos Y4+X28=32 — `fernandocarrerar`
  `voicebox-y-cpu/cpu2/gpu/tpu` (vigilante X no los cubre) + 7 cuentas X ×
  cpu/cpu2/gpu/tpu. Credenciales solo por ruta: X
  `~/.kaggle/testing-accounts.json`, Y `~/.kaggle/kaggle.json`, nunca impresas.
  Validación `py_compile` OK + `bash -n` OK antes de ejecutar.
- Guarda anti-duplicado estricta intacta: descarga SOLO COMPLETE sin marker
  `.descargado` y sin wav previos completos (X ≥18, Y ≥12 jobs/kernel: SKIP
  antes de status/DL); re-chequeo tras status, antes/durante DL (staging) y
  antes de mover; staging + RIFF doble + sha256 staging/final (+manifest si
  aplica), marker solo tras verificar RIFF/sha256. Sin candidatos COMPLETE
  descargables, no se creó `cq2-staging`.
- Watch lanzado desacoplado (`setsid`, pid289376) 16:56:07 MST para no chocar
  con timeout de herramienta; los 3 barridos completos son los de abajo.
- Vigilante pid18514 / repush pid18515 vivos únicos en arranque, cada barrido
  (logs `loops:` 16:56/17:06/17:16 MST) y cierre 17:26 MST; no duplicados,
  no parados, sin relanzamiento necesario. Oleadas solo vía repush existente
  bajo lock; cero push directo a Kaggle, cero cómputo en locales de Rubén,
  solo Kaggle, cero audios no-Kaggle, kmap intacto, nada en `/tmp`,
  sin commit/push (lo hace el coordinador CQ).

## Barridos (Y4+X28 = 32 candidatos)

| barrido | inicio MST | fin MST | rc | descargas | SKIP_18wav (X cpu/cpu2/tpu) | NO_COMPLETE QUEUED (Y4 + X-gpu7) |
|---|---|---|---|---|---|---|
| 1/3 | 16:56:08 | 17:05:29 | 0 | 0 | 21 | 11 |
| 2/3 | 17:06:30 | 17:12:56 | 0 | 0 | 21 | 11 |
| 3/3 | 17:16:58 | 17:24:00 | 0 | 0 | 21 | 11 |

- Watch completo rc=0, `CQ2_WATCH fin` 17:24:00 MST (`cq2-watch.log`,
  `cq2-watch-stdout.log` 8,100 B c/u).
- `fernandocarrerar voicebox-y-{cpu,cpu2,gpu,tpu}` QUEUED 4/4 en los 3 barridos
  (status SDK rc=0, `NO_COMPLETE_sin_DL` 11/32 por barrido en
  `cq2-download-{1,2,3}.json`); los 7 `voicebox-x-gpu` QUEUED en los 3
  barridos; X cpu/cpu2/tpu (21) ya con 18 wav en destino en los 3
  (`SKIP_18wav_ya_en_destino_no_duplicar` 21/32 por barrido).
  Destinos Y al cierre: 0 wav, sin marker. Sin COMPLETE descargable ni
  MOVIDO en logs.
- 🟡 espera 0→1 entre barridos 2 y 3, NO de CQ2: el vigilante creó
  `audios/continuo-kaggle/pabloalboreda-voicebox-x-cpu/.espera-descarga`
  17:13:38 MST (ese destino ya tiene 18 wav sin marker; CQ2 lo SKIPea por
  guarda anti-duplicado y solo borra `.espera-descarga` tras mover, cosa que
  no ocurrió). Queda en manos del vigilante pid18514.
- Evidencia: `cq2-download.py`, `cq2-watch.sh`, `cq2-watch.log`,
  `cq2-watch-stdout.log`, `cq2-download-{1,2,3}.log/.json`,
  `cq2-download.json`.

## Conteo antes/después (doble lectura final 17:26 MST, idéntica)

| métrica | antes (16:55) | después (17:26) |
|---|---|---|
| wav | 840 | 840 |
| bytes wav | 912,947,296 | 912,947,296 |
| RIFF/WAVE | 840/840 | 840/840 |
| markers `.descargado` | 31 | 31 |
| `.part` | 0 | 0 |
| espera `.espera-descarga` | 0 | 1 (vigilante, ver arriba) |
| wav 0B | 0 | 0 |
| descargas CQ2 | — | 0 |
| duplicados | — | 0 |

Sin commit/push GitHub (según tarea; coordinador CQ). Relevo: próximos
COMPLETE entre Y4 QUEUED (sin vigilante propio: descargar con
`cq2-download.py`) y los 7 x-gpu QUEUED; vigilante pid18514/repush pid18515
vivos únicos sin duplicar; espera de pabloalboreda x-cpu en manos del
vigilante.
