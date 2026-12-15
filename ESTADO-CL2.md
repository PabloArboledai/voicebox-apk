# ESTADO-CL2 — descarga VOICEBOX solo Kaggle

Fecha: 2026-12-15 12:43–13:07 MST · Workspace: `~/workspace/voicebox-apk` · Destino: `audios/continuo-kaggle/`

## Resultado: 🟢 3 barridos X28 rc=0, 0 descargas CL2, 0 duplicados

- Baseline tarea CK: wav840, bytes912,947,296, markers33, `.part`0, espera2,
  X1C+9R+18Q. Verificado CL2 inicio 12:43 MST (doble lectura idéntica):
  wav840, bytes912,947,296, RIFF840/840, markers31, `.part`0, espera0, cero 0B
  (markers/espera ya rotados por los loops vivos antes del barrido 1).
- Vigilante pid3367 / repush pid3368 vivos únicos todo el turno (01:59:10
  elapsed al cierre 13:07 MST), no duplicados ni parados; relanzamiento
  único solo si muerto con re-chequeo pgrep exacto (no hizo falta).
- Adaptación `ck2-download.py`/`ck2-watch.sh` → `cl2-download.py`/`cl2-watch.sh`
  (sed ck2→cl2/CK2→CL2 + baseline CL2 en docstring/comentario); validación
  `py_compile` OK + `bash -n` OK antes de ejecutar.
- Guarda anti-duplicado intacta: descarga SOLO COMPLETE sin marker y sin
  18 wav previos; SKIP si marker `.descargado` o ≥18 wav en destino antes de
  status/DL; re-chequeo tras status, antes/durante DL y antes de mover
  (no reintentar si el vigilante ya puso wav/marker); staging `cl2-staging` +
  RIFF doble + sha256 staging/final (+manifest si aplica), marker solo tras
  verificar. Sin candidatos COMPLETE descargables, no se creó `cl2-staging`.
- Oleadas solo vía repush existente pid3368 bajo lock; cero push directo a
  Kaggle, cero cómputo en locales de Rubén, solo Kaggle, cero audios
  no-Kaggle, kmap no tocado, credenciales por ruta
  (`~/.kaggle/testing-accounts.json`) nunca impresas, nada en `/tmp`,
  no push GitHub.

## Barridos (X28 = 7 cuentas × cpu/cpu2/gpu/tpu)

| barrido | inicio MST | fin MST | rc | descargas | SKIP_18wav | SKIP_marker | NO_COMPLETE (x-gpu QUEUED) |
|---|---|---|---|---|---|---|---|
| 1/3 | 12:44 | 12:45 | 0 | 0 | 21 | 0 | 7 |
| 2/3 | 12:54 | 12:57 | 0 | 0 | 21 | 0 | 7 |
| 3/3 | 13:04 | 13:06 | 0 | 0 | 21 | 0 | 7 |

- Los 7 `voicebox-x-gpu` QUEUED en los 3 barridos (status SDK rc=0);
  cpu/cpu2/tpu (21) ya con 18 wav en destino en los 3 barridos.
- Rotación propia de los loops durante el turno (no de CL2, 0 DL):
  markers 31 estables en barridos (pico transitorio 32 a las 13:00–13:03 MST);
  bytes transitorios 911,357,492 / RIFF839 al inicio del barrido 2,
  restaurados a 912,947,296 / RIFF840 al fin del barrido 2;
  espera 0→1, final en `descargaintelectual7-voicebox-x-tpu`.
- Evidencia: `cl2-download.py`, `cl2-watch.sh`, `cl2-watch.log`,
  `cl2-watch-stdout.log`, `cl2-download-{1,2,3}.log/.json`, `cl2-download.json`.

## Conteo final (doble lectura 13:07 MST, idéntica)

| métrica | valor |
|---|---|
| wav | 840 |
| bytes wav | 912,947,296 |
| RIFF/WAVE | 840/840 |
| markers `.descargado` | 31 |
| `.part` | 0 |
| espera `.espera-descarga` | 1 (`descargaintelectual7-voicebox-x-tpu`) |
| wav 0B | 0 |
| descargas CL2 | 0 |
| duplicados | 0 |

Sin commit/push GitHub (commitea el coordinador con recibo). Relevo: próximos
COMPLETE entre los X en curso y los 7 x-gpu QUEUED; vigilante/repush vivos
sin duplicar.
