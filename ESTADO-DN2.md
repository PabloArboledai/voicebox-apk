# ESTADO-DN2 — descarga VOICEBOX solo Kaggle (2026-12-16)

Hora Ciudad Juárez (MST, UTC-7). Workspace `~/workspace/voicebox-apk`, destino `audios/continuo-kaggle`. Solo Kaggle: cero cómputo en locales de Rubén, cero audios no-Kaggle, kmap intacto solo lectura, credenciales solo por ruta (nunca valores), nada en `/tmp`, cero push directo a Kaggle. Oleadas solo vía repush existente bajo lock.

## Baseline y arranque
- Baseline DM dado: wav 894, RIFF 894/894, markers 34, `.part` 0, espera 0; X 1R+26Q+1C, Y fernandocarrerar 3C+gpu QUEUED; vigilante pid 1900 / repush pid 2163 vivos; commit 825374c sin recibo.
- Doble lectura propia 04:54:05 MST: wav 894, bytes 975584980, RIFF 894, markers 34, `.part` 0, espera 0 (ambas lecturas idénticas). HEAD `825374c` confirmado.
- Scripts adaptados de `dm2-download.py`/`dm2-watch.sh` → `dn2-download.py`/`dn2-watch.sh` (sed dm2→dn2/DM2→DN2 + baseline DN en cabeceras): `py_compile=OK`, `bash -n=OK`. Guarda anti-duplicado estricta: COMPLETE con 18 wav previos o marker `.descargado` = SKIP (también si wav/marker aparece tras status/antes/durante DL); marker solo tras RIFF doble + sha256 staging/final + sha256 de manifest OK (`manifest_checked>0` y `manifest_sha_ok is True`); staging `dn2-staging` reanudable (parcial no se borra); timeout DL 3600, `--page-size 200`.
- Loops al arranque (pgrep exacto): vigilante único pid 1900 (`x-kaggle-vigilante.py`), repush único pid 2163 (`bash x-repush-loop.sh`). No duplicados, no parados.
- Watch lanzado desacoplado con `setsid`: pid 125178, inicio 04:54:44 MST, 3 barridos Y4+X28=32 en ~0/10/20 min.

## Barridos (evidencia: `dn2-watch.log`, `dn2-download-{1,2,3}.log/.json`)
| Barrido | Inicio–fin MST | rc | SKIP marker | SKIP 18wav | QUEUED (status) | COMPLETE sin guarda | Descargas reales (MOVIDO) | Conteo antes→después |
|---|---|---|---|---|---|---|---|---|
| 1 | 04:54:44–04:56:13 | 0 | 3 (Y cpu/cpu2/tpu) | 21 | 8 (7 x-gpu + y-gpu) | 0 | 0 | wav 894→894, bytes 975584980→975584980, RIFF 894, markers 34→34, .part 0, espera 0 |
| 2 | 05:05:14–05:07:27 | 0 | 3 (Y cpu/cpu2/tpu) | 21 | 8 (7 x-gpu + y-gpu) | 0 | 0 | wav 894→894, bytes 975584980→975584980, RIFF 894, markers 34→34, .part 0, espera 0 |
| 3 | 05:15:32–05:17:10 | 0 | 3 (Y cpu/cpu2/tpu) | 21 | 8 (7 x-gpu + y-gpu) | 0 | 0 | wav 894→894, bytes 975584980→975584980, RIFF 894, markers 34→34, .part 0, espera 0 |

- `DN2_WATCH fin` 05:17:11 MST, elapsed 22 min, markers 34. Watch ya no corre (pgrep exacto solo vigilante/repush).
- Descargas reales DN2: **0** en los 3 barridos; duplicados: **0**. Ningún candidato llegó COMPLETE sin marker/18wav: los 24 no-gpu ya estaban en destino (3 SKIP marker + 21 SKIP 18wav) y los 8 gpu (7 x-gpu + fernandocarrerar y-gpu) dieron `SDK status QUEUED {}` en los 3 barridos. Sin DL no se creó `dn2-staging`.

## Conteo final (doble lectura independiente, 05:17:57 MST)
- Lectura 1 y 2 idénticas: wav **894**, bytes 975584980, RIFF/WAVE **894/894**, markers 34, `.part` 0, espera 0, wav 0B: 0.
- Delta vs baseline DM: wav +0, bytes +0, markers 34→34, `.part` 0→0, espera 0→0.

## Loops al cierre
- Vigilante: 1 único, pid 1900 vivo. Repush: 1 único, pid 2163 vivo. Watch DN2: terminado. Ningún loop duplicado ni parado por DN2; ningún relanzamiento necesario. Cero push directo; oleadas solo vía repush existente bajo lock.
