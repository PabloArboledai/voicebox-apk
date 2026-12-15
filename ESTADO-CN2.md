# ESTADO-CN2 — descarga VOICEBOX solo Kaggle

Fecha: 2026-12-15 14:48–15:28 MST · Workspace: `~/workspace/voicebox-apk` · Destino: `audios/continuo-kaggle/`

## Resultado: 🟢 3 barridos Y4+X28=32 rc=0, 0 descargas CN2, 0 duplicados

- Baseline tarea: wav840, markers31, `.part`0. Verificado CN2 inicio 14:51 MST
  (doble lectura idéntica): wav840, bytes912,947,296, RIFF840/840, markers31,
  `.part`0, espera0, cero 0B.
- Adaptación `cm2-download.py`/`cm2-watch.sh` → `cn2-download.py`/`cn2-watch.sh`
  (+ `cn2-watch-resume.sh`): candidatos Y4+X28=32 — `fernandocarrerar`
  `voicebox-y-cpu/cpu2/gpu/tpu` (destinos
  `audios/continuo-kaggle/fernandocarrerar-voicebox-y-*`, vigilante X no los
  cubre) + 7 cuentas X × cpu/cpu2/gpu/tpu. Credenciales solo por ruta:
  X `~/.kaggle/testing-accounts.json` (kgat), Y `~/.kaggle/kaggle.json`
  (clásica username+key, SDK `username+password`, CLI `KAGGLE_USERNAME/KEY`),
  nunca impresas. Validación `py_compile` OK + `bash -n` OK antes de ejecutar.
- Guarda anti-duplicado estricta intacta: descarga SOLO COMPLETE sin marker
  `.descargado` y sin wav previos completos (X ≥18, Y ≥12 jobs/kernel: SKIP
  antes de status/DL); re-chequeo tras status, antes/durante DL (staging) y
  antes de mover — nunca reintentar si el vigilante ya puso wav/marker;
  staging `cn2-staging` + RIFF doble + sha256 staging/final (+manifest si
  aplica), marker solo tras verificar. Sin candidatos COMPLETE descargables,
  no se creó `cn2-staging`.
- Vigilante pid5017/repush pid5108 vivos únicos al arranque, no duplicados ni
  parados por CN2. Dos reinicios de servicio mataron loops+watch a mitad del
  barrido 2 (~15:05 MST intento 15:02 y ~15:12 MST resume 15:09; conteo intacto
  wav840/markers31/`.part`0/espera0 tras cada uno; logs conservados
  `cn2-download-2-interrumpido.log` y `cn2-download-2-interrumpido-resume.log`):
  relanzamiento único de cada loop tras re-chequeo pgrep exacto
  (5256/5497, luego 18514/18515 vivos únicos al cierre 15:27 MST) y barrido 2
  rehecho en primer plano; barrido 3 en primer plano.
- Oleadas solo vía repush existente bajo lock; cero push directo a Kaggle,
  cero cómputo en locales de Rubén, solo Kaggle, kmap no tocado, nada en
  `/tmp`, no git.

## Barridos (Y4+X28 = 32 candidatos)

| barrido | inicio MST | fin MST | rc | descargas | SKIP_18wav (X cpu/cpu2/tpu) | NO_COMPLETE QUEUED (Y4 + X-gpu7) |
|---|---|---|---|---|---|---|
| 1/3 | 14:52 | 15:01 | 0 | 0 | 21 | 11 |
| 2/3 (rehecho; intentos 15:02 y 15:09 interrumpidos por reinicios de servicio) | 15:15 | 15:24 | 0 | 0 | 21 | 11 |
| 3/3 | 15:24 | 15:27 | 0 | 0 | 21 | 11 |

- `fernandocarrerar voicebox-y-{cpu,cpu2,gpu,tpu}` QUEUED 4/4 en los 3 barridos
  (status SDK rc=0, credencial clásica OK); los 7 `voicebox-x-gpu` QUEUED en
  los 3 barridos; X cpu/cpu2/tpu (21) ya con 18 wav en destino en los 3.
  Destinos Y al cierre: 0 wav, sin marker (solo `.ultimo-push`).
- Evidencia: `cn2-download.py`, `cn2-watch.sh`, `cn2-watch-resume.sh`,
  `cn2-watch.log`, `cn2-watch-stdout.log`, `cn2-watch-resume-stdout.log`,
  `cn2-download-{1,2,3}.log/.json`, `cn2-download-2-interrumpido*.log`,
  `cn2-download.json`.

## Conteo antes/después (doble lectura final 15:27 MST, idéntica)

| métrica | antes (14:51) | después (15:27) |
|---|---|---|
| wav | 840 | 840 |
| bytes wav | 912,947,296 | 912,947,296 |
| RIFF/WAVE | 840/840 | 840/840 |
| markers `.descargado` | 31 | 31 |
| `.part` | 0 | 0 |
| espera `.espera-descarga` | 0 | 0 |
| wav 0B | 0 | 0 |
| descargas CN2 | — | 0 |
| duplicados | — | 0 |

Sin commit/push GitHub (no git, según tarea). Relevo: próximos COMPLETE entre
Y4 QUEUED (sin vigilante propio: descargar con `cn2-download.py`) y los 7
x-gpu QUEUED; vigilante pid18514/repush pid18515 vivos únicos sin duplicar.
