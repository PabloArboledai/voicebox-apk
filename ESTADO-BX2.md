# BX2 descarga VOICEBOX SOLO KAGGLE — cierre 04:47 MST Dec 15

**Resultado: 3 barridos X28 rc=0, cero COMPLETE, cero descargas, cero duplicados. Sin audios nuevos.**

## Adaptación
- `bx2-download.py` desde `bw2-download.py` + `bx2-watch.sh` desde `bw2-watch.sh` (py_compile + bash -n OK).
- Anti-duplicado estricto: marker `.descargado` → SKIP sin status/DL; COMPLETE con wav previos en `audios/continuo-kaggle/<cuenta>-<slug>/` → SKIP (no reintentar si el vigilante ya puso wav/marker, re-verificación antes de DL/mover y durante DL).
- Descarga solo COMPLETE sin marker y sin wav previos → staging `bx2-staging/` (nunca se creó: sin COMPLETE), RIFF/WAVE doble lectura + sha256 en staging y tras mover; marker solo tras verificar rc=0 + RIFF + sha256 coincidente.
- Oleadas solo vía repush existente pid5329 bajo lock; cero push directo. Vigilante pid4554/repush pid5329 únicos vivos todo el BX2, no duplicados ni relanzados ni parados (watch solo registra loops).
- Cero cómputo locales Rubén, solo Kaggle, credenciales por ruta (`~/.kaggle/testing-accounts.json`, nunca impresas), kmap intacto (sin tocar).

## Barridos (MST; logs internos UTC)
| # | Inicio–fin | rc | X28 status | Acción |
|---|---|---|---|---|
| 1 | 04:23–04:29 | 0 | 0 COMPLETE, 8 RUNNING, 20 QUEUED | 28 NO_COMPLETE_sin_DL |
| 2 | 04:33–04:34 | 0 | 0 COMPLETE, 8 RUNNING, 20 QUEUED | 28 NO_COMPLETE_sin_DL |
| 3 | 04:43–04:47 | 0 | 0 COMPLETE, 11 RUNNING, 17 QUEUED | 28 NO_COMPLETE_sin_DL |

Evidencia: `bx2-watch.log`, `bx2-download-{1,2,3}.log/.json` (28 STATUS por barrido, BX2_DONE).

## Conteo final verificado (04:47 MST, independiente)
- wav **840**, bytes_wav **912,947,296**, RIFF/WAVE 840/840 (conteo del barrido 3), markers `.descargado` **31**, `.part` 0, `.espera-descarga` 0, wav 0B: 0.
- Baseline BX era markers32/espera1; al inicio BX2 ya markers31/espera0 (consumido por el ciclo vigilante/repush existente, no por BX2). wav/bytes idénticos a baseline BW/BX: nada nuevo, nada duplicado.
- Loops al cierre: vigilante pid4554 + repush pid5329 únicos vivos.

Relevo: próximos COMPLETE entre los 11 X RUNNING del barrido 3; vigilante/repush vivos sin duplicar.
