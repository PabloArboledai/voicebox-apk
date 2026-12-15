# ESTADO-CK2 — descarga VOICEBOX solo Kaggle

Fecha: 2026-12-15 12:15–12:38 MST · Workspace: `~/workspace/voicebox-apk` · Destino: `audios/continuo-kaggle/`

## Resultado: 🟢 3 barridos X28 rc=0, 0 descargas CK2, 0 duplicados

- Baseline verificado 12:15 MST (doble lectura idéntica): wav840,
  bytes912,947,296, RIFF840/840, markers33, `.part`0, espera2, cero 0B; X7R.
  Espera inicial: `miguelmartinez119-voicebox-x-cpu2`,
  `pabloalboreda-voicebox-x-cpu2`.
- Vigilante pid3367 / repush pid3368 vivos únicos todo el turno (01:30:05
  elapsed al cierre 12:38 MST), no duplicados ni parados; relanzamiento
  único solo si muerto con re-chequeo pgrep exacto (no hizo falta).
- Adaptación `cj2-download.py`/`cj2-watch.sh` → `ck2-download.py`/`ck2-watch.sh`
  (sed cj2→ck2/CJ2→CK2 + baseline CK2 en docstring/comentario); validación
  `py_compile` OK + `bash -n` OK antes de ejecutar.
- Guarda anti-duplicado intacta: SKIP si marker `.descargado` o ≥18 wav en
  destino antes de status/DL; re-chequeo tras status, antes/durante DL y antes
  de mover (no reintentar si marker apareció); staging `ck2-staging` + RIFF
  doble + sha256 staging/final (+manifest si aplica), marker solo tras verificar.
  Sin candidatos COMPLETE descargables, no se creó `ck2-staging`.
- Oleadas solo vía repush existente bajo lock; cero push directo a Kaggle,
  cero cómputo en locales de Rubén, solo Kaggle, credenciales por ruta
  (`~/.kaggle/testing-accounts.json`) nunca impresas, nada en `/tmp`.

## Barridos (X28 = 7 cuentas × cpu/cpu2/gpu/tpu)

| barrido | inicio MST | rc | descargas | SKIP_18wav | SKIP_marker | NO_COMPLETE (x-gpu QUEUED) |
|---|---|---|---|---|---|---|
| 1/3 | 12:16 | 0 | 0 | 19 | 2 | 7 |
| 2/3 | 12:27 | 0 | 0 | 21 | 0 | 7 |
| 3/3 | 12:36 | 0 | 0 | 19 | 2 | 7 |

- Los 7 `voicebox-x-gpu` QUEUED en los 3 barridos (status SDK rc=0);
  cpu/cpu2/tpu ya con 18 wav en destino.
- Rotación propia de los loops durante el turno (no de CK2, 0 DL):
  markers 33→31 (12:23 MST) →33 (12:32 MST); bytes transitorios
  911,766,068 al fin del barrido 2, restaurados a 912,947,296 en el 3;
  espera final en `desintel-voicebox-x-cpu2` y
  `miguelmartinez119-voicebox-x-tpu`.
- Evidencia: `ck2-download.py`, `ck2-watch.sh`, `ck2-watch.log`,
  `ck2-watch-stdout.log`, `ck2-download-{1,2,3}.log/.json`, `ck2-download.json`.

## Conteo final (doble lectura 12:38 MST, idéntica)

| métrica | valor |
|---|---|
| wav | 840 |
| bytes wav | 912,947,296 |
| RIFF/WAVE | 840/840 |
| markers `.descargado` | 33 |
| `.part` | 0 |
| espera `.espera-descarga` | 2 |
| wav 0B | 0 |
| descargas CK2 | 0 |
| duplicados | 0 |

Sin commit/push (commitea el coordinador con recibo). Relevo: próximos COMPLETE
entre los X RUNNING y los 7 x-gpu QUEUED; vigilante/repush vivos sin duplicar.
