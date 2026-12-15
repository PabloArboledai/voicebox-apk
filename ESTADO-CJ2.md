# ESTADO-CJ2 — descarga VOICEBOX solo Kaggle

Fecha: 2026-12-15 11:45–12:09 MST · Workspace: `~/workspace/voicebox-apk` · Destino: `audios/continuo-kaggle/`

## Resultado: 🟢 3 barridos X28 rc=0, 0 descargas CJ2, 0 duplicados

- Baseline CJ verificado 11:46 MST: wav840, bytes912,947,296, RIFF840/840,
  markers32, `.part`0, espera1, cero 0B; X1C+9R (brief CJ).
- Vigilante pid3367 / repush pid3368 vivos únicos todo el turno (01:01:34
  elapsed al cierre 12:09 MST), no duplicados ni parados.
- Adaptación `ci2-download.py`/`ci2-watch.sh` → `cj2-download.py`/`cj2-watch.sh`
  (sed ci2→cj2/CI2→CJ2 + docstring baseline CJ); validación
  `py_compile` OK + `bash -n` OK antes de ejecutar.
- Guarda anti-duplicado intacta: SKIP si marker `.descargado` o ≥18 wav en
  destino antes de status/DL; re-chequeo tras status, antes/durante DL y antes
  de mover (no reintentar si marker apareció); staging `cj2-staging` + RIFF
  doble + sha256 staging/final (+manifest si aplica), marker solo tras verificar.
  Sin candidatos COMPLETE descargables, no se creó `cj2-staging`.
- Oleadas solo vía repush existente bajo lock; cero push directo a Kaggle,
  cero cómputo en locales de Rubén, solo Kaggle, credenciales por ruta
  (`~/.kaggle/testing-accounts.json`) nunca impresas, nada en `/tmp`.

## Barridos (X28 = 7 cuentas × cpu/cpu2/gpu/tpu)

| barrido | inicio MST | rc | descargas | SKIP_18wav | SKIP_marker | NO_COMPLETE (x-gpu QUEUED) |
|---|---|---|---|---|---|---|
| 1/3 | 11:47 | 0 | 0 | 20 | 1 | 7 |
| 2/3 | 11:57 | 0 | 0 | 20 | 1 | 7 |
| 3/3 | 12:07 | 0 | 0 | 19 | 2 | 7 |

- Los 7 `voicebox-x-gpu` QUEUED en los 3 barridos (status SDK rc=0,
  64–87 s c/u por contención); cpu/cpu2/tpu ya con 18 wav en destino.
- Entre barrido 2 y 3 el vigilante/repush rotó markers 32→33 y espera 1→2
  (actividad propia de los loops, no de CJ2): al cierre espera en
  `miguelmartinez119-voicebox-x-cpu2` y `pabloalboreda-voicebox-x-cpu2`.
- Evidencia: `cj2-download.py`, `cj2-watch.sh`, `cj2-watch.log`,
  `cj2-watch-stdout.log`, `cj2-download-{1,2,3}.log/.json`, `cj2-download.json`.

## Conteo final (doble lectura 12:09 MST, idéntica)

| métrica | valor |
|---|---|
| wav | 840 |
| bytes wav | 912,947,296 |
| RIFF/WAVE | 840/840 |
| markers `.descargado` | 33 |
| `.part` | 0 |
| espera `.espera-descarga` | 2 |
| wav 0B | 0 |
| descargas CJ2 | 0 |
| duplicados | 0 |

Sin commit (commitea el coordinador CJ con recibo). Relevo: próximos COMPLETE
entre los X RUNNING y los 7 x-gpu QUEUED; vigilante/repush vivos sin duplicar.
