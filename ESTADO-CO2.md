# ESTADO-CO2 — descarga VOICEBOX solo Kaggle

Fecha: 2026-12-15 15:36–16:03 MST · Workspace: `~/workspace/voicebox-apk` · Destino: `audios/continuo-kaggle/`

## Resultado: 🟢 3 barridos Y4+X28=32 rc=0, 0 descargas CO2, 0 duplicados

- Leído: `ESTADO-CN.md`, `ESTADO-CN2.md`, `ESTADO-CM4-OLEADA-Y.md`.
  Baseline CN 15:29 MST: wav840, bytes912,947,296, markers31, X8R+20Q,
  Y `fernandocarrerar` QUEUED4/4 (`voicebox-y-cpu/cpu2/gpu/tpu`),
  kmap intacto solo lectura, docs 12a46bc.
- Verificado CO2 inicio 15:36 MST (doble lectura idéntica): wav840,
  bytes912,947,296, RIFF840/840, markers31, `.part`0, espera0, cero 0B;
  destinos Y 0 wav sin marker.
- Adaptación `cn2-download.py`/`cn2-watch.sh` → `co2-download.py`/`co2-watch.sh`
  (staging `co2-staging`, json/logs `co2-*`, header/pids actualizados):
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
  no se creó `co2-staging`.
- Vigilante pid18514 / repush pid18515 vivos únicos en arranque, cada barrido
  y cierre 16:03 MST; no duplicados, no parados, sin relanzamiento necesario.
  Oleadas solo vía repush existente bajo lock; cero push directo a Kaggle,
  cero cómputo en locales de Rubén, solo Kaggle, kmap no tocado, nada en
  `/tmp`, sin commit/push.

## Barridos (Y4+X28 = 32 candidatos)

| barrido | inicio MST | fin MST | rc | descargas | SKIP_18wav (X cpu/cpu2/tpu) | NO_COMPLETE QUEUED (Y4 + X-gpu7) |
|---|---|---|---|---|---|---|
| 1/3 | 15:38 | 15:46 | 0 | 0 | 21 | 11 |
| 2/3 | 15:48 | 15:53 | 0 | 0 | 21 | 11 |
| 3/3 | 15:58 | 16:03 | 0 | 0 | 21 | 11 |

- Watch completo rc=0 16:03:23 MST (`co2-watch-stdout.log`).
- `fernandocarrerar voicebox-y-{cpu,cpu2,gpu,tpu}` QUEUED 4/4 en los 3 barridos
  (status rc=0; barrido 1 y-cpu2 por fallback CLI, resto SDK); los 7
  `voicebox-x-gpu` QUEUED en los 3 barridos; X cpu/cpu2/tpu (21) ya con 18 wav
  en destino en los 3. Destinos Y al cierre: 0 wav, sin marker.
- Evidencia: `co2-download.py`, `co2-watch.sh`, `co2-watch.log`,
  `co2-watch-stdout.log`, `co2-download-{1,2,3}.log/.json`,
  `co2-download.json`.

## Conteo antes/después (doble lectura final 16:03 MST, idéntica)

| métrica | antes (15:36) | después (16:03) |
|---|---|---|
| wav | 840 | 840 |
| bytes wav | 912,947,296 | 912,947,296 |
| RIFF/WAVE | 840/840 | 840/840 |
| markers `.descargado` | 31 | 31 |
| `.part` | 0 | 0 |
| espera `.espera-descarga` | 0 | 0 |
| wav 0B | 0 | 0 |
| descargas CO2 | — | 0 |
| duplicados | — | 0 |

Sin commit/push GitHub (según tarea). Relevo: próximos COMPLETE entre
Y4 QUEUED (sin vigilante propio: descargar con `co2-download.py`) y los 7
x-gpu QUEUED; vigilante pid18514/repush pid18515 vivos únicos sin duplicar.
