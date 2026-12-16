# ESTADO-CR2 — descarga VOICEBOX solo Kaggle

Fecha: 2026-12-15 17:37–18:02 MST · Workspace: `~/workspace/voicebox-apk` · Destino: `audios/continuo-kaggle/`

## Resultado: 🟢 3 barridos Y4+X28=32 rc=0, 0 descargas CR2, 0 duplicados

- Leído: `ESTADO-CQ.md`, `ESTADO-CQ2.md`, `cq2-download.py`, `cq2-watch.sh`
  (y `ESTADO-CR.md` del coordinador). Baseline CQ: wav840, markers31,
  espera1, Y `fernandocarrerar` QUEUED4/4, X8R, vigilante pid4350 /
  repush pid7377 vivos.
- Verificado CR2 inicio 17:38 MST: wav840, bytes912,947,296, markers31,
  `.part`0, espera1 (`pabloalboreda-voicebox-x-cpu/.espera-descarga`);
  destinos Y (`fernandocarrerar-voicebox-y-cpu/cpu2/gpu/tpu`) 0 wav sin
  marker; vigilante pid4350/repush pid7377 únicos vivos.
- Adaptación `cq2-download.py`/`cq2-watch.sh` → `cr2-download.py`/`cr2-watch.sh`
  (`sed cq2→cr2`, `CQ2→CR2`, staging `cr2-staging`, json/logs `cr2-*`,
  cabeceras actualizadas a 17:38 MST baseline CQ pid4350/7377 espera1,
  sin restos cq2/cp2/pid18514/18515): candidatos Y4+X28=32 —
  `fernandocarrerar` `voicebox-y-cpu/cpu2/gpu/tpu` (vigilante X no los
  cubre) + 7 cuentas X × cpu/cpu2/gpu/tpu. Credenciales solo por ruta:
  X `~/.kaggle/testing-accounts.json`, Y `~/.kaggle/kaggle.json`, nunca
  impresas. Validación `py_compile` OK + `bash -n` OK antes de ejecutar.
- Guarda anti-duplicado estricta intacta: COMPLETE con 18 wav previos (X;
  Y ≥12 jobs/kernel) o marker `.descargado` en destino = SKIP antes de
  status/DL, nunca re-descargar ni duplicar; descarga solo COMPLETE sin
  marker y sin wav previos completos; re-chequeo tras status,
  antes/durante DL (staging) y antes de mover; staging + RIFF doble +
  sha256 staging/final (+manifest si aplica), marker solo tras verificar
  RIFF/sha256. Sin candidatos COMPLETE descargables, no se creó
  `cr2-staging`.
- Watch lanzado desacoplado (`setsid`, pid31341) 17:38:30 MST.
- Vigilante pid4350 / repush pid7377 vivos únicos en arranque, cada
  barrido (logs `loops:` 17:38/17:48/17:58 MST) y cierre 18:02 MST; no
  duplicados, no parados, sin relanzamiento necesario. Oleadas solo vía
  repush existente bajo lock; cero push directo a Kaggle, cero cómputo en
  locales de Rubén, solo Kaggle, cero audios no-Kaggle, kmap intacto,
  nada en `/tmp`, sin commit/push GitHub (lo hace el coordinador CR).

## Barridos (Y4+X28 = 32 candidatos)

| barrido | inicio MST | fin MST | rc | descargas | SKIP anti-duplicado | NO_COMPLETE QUEUED (Y4 + X-gpu7) |
|---|---|---|---|---|---|---|
| 1/3 | 17:38:31 | 17:42:38 | 0 | 0 | 21 SKIP_18wav | 11 |
| 2/3 | 17:48:40 | 17:49:45 | 0 | 0 | 20 SKIP_18wav + 1 SKIP_marker | 11 |
| 3/3 | 17:58:50 | 18:02:00 | 0 | 0 | 21 SKIP_18wav | 11 |

- Watch completo rc=0, `CR2_WATCH fin` 18:02:01 MST (`cr2-watch.log`,
  `cr2-watch-stdout.log` 8,768 B c/u).
- `fernandocarrerar voicebox-y-{cpu,cpu2,gpu,tpu}` QUEUED 4/4 en los 3
  barridos (status SDK rc=0, `NO_COMPLETE_sin_DL` 11/32 por barrido en
  `cr2-download-{1,2,3}.json`); los 7 `voicebox-x-gpu` QUEUED en los 3
  barridos; X cpu/cpu2/tpu (21) ya con 18 wav en destino
  (`SKIP_18wav_ya_en_destino_no_duplicar`). Destinos Y al cierre: 0 wav,
  sin marker. Sin COMPLETE descargable ni MOVIDO en logs.
- 🟢 Movimiento del vigilante/repush entre barridos, NO de CR2: el
  vigilante escribió el marker de `pabloalboreda-voicebox-x-cpu` ~17:45
  MST (markers 31→32; barrido 2 lo SKIPeó por marker, sin duplicar) y el
  repush existente consumió marker+espera y relanzó esa oleada (POST
  `pabloalboreda voicebox-x-cpu` en `cq-repush.log`; markers 32→31,
  espera 1→0 antes del barrido 3, que lo SKIPeó por 18 wav). Oleada solo
  vía repush bajo lock, como manda la regla.
- Evidencia: `cr2-download.py`, `cr2-watch.sh`, `cr2-watch.log`,
  `cr2-watch-stdout.log`, `cr2-download-{1,2,3}.log/.json`,
  `cr2-download.json`.

## Conteo antes/después (doble lectura final 18:02 MST, idéntica)

| métrica | antes (17:38) | después (18:02) |
|---|---|---|
| wav | 840 | 840 |
| bytes wav | 912,947,296 | 912,947,296 |
| RIFF/WAVE | 840/840 | 840/840 |
| markers `.descargado` | 31 | 31 (32 transitorio vigilante/repush) |
| `.part` | 0 | 0 |
| espera `.espera-descarga` | 1 | 0 (consumida por repush) |
| wav 0B | 0 | 0 |
| descargas CR2 | — | 0 |
| duplicados | — | 0 |

Sin commit/push GitHub (según tarea; coordinador CR). Relevo: próximos
COMPLETE entre Y4 QUEUED (sin vigilante propio: descargar con
`cr2-download.py`), los 7 x-gpu QUEUED y la oleada nueva de
`pabloalboreda` x-cpu; vigilante pid4350/repush pid7377 vivos únicos sin
duplicar.
