# ESTADO-DO2 — descarga VOICEBOX solo Kaggle (2026-12-16)

Hora Ciudad Juárez (MST, UTC-7). Workspace `~/workspace/voicebox-apk`, destino `audios/continuo-kaggle`. Solo Kaggle: cero cómputo en locales de Rubén, cero audios no-Kaggle, kmap intacto solo lectura, credenciales solo por ruta (`~/.kaggle/testing-accounts.json`, `~/.kaggle/kaggle.json`; nunca valores), nada en `/tmp`, cero push directo a Kaggle. Oleadas solo vía repush existente bajo lock.

## Baseline y arranque
- Baseline DO dado (`ESTADO-DO.md` 05:25): wav 894, X 2R+26Q+0C, Y fernandocarrerar 3C+gpu QUEUED, vigilante pid 1900 / repush pid 2163 únicos vivos, commit `eee6bcc` sin recibo.
- Doble lectura propia 05:27:00 MST (ambas idénticas): wav 894, bytes 975584980, RIFF/WAVE 894, markers 34, `.part` 0, espera 0. HEAD `eee6bcc` confirmado.
- Scripts adaptados de `dn2-download.py`/`dn2-watch.sh` → `do2-download.py`/`do2-watch.sh` (sed dn2→do2/DN2→DO2 + baseline DO en cabeceras, salidas `do2-*`, staging `do2-staging`): `py_compile=OK`, `bash -n=OK`, sin restos dn2. Guarda anti-duplicado estricta: COMPLETE con 18 wav previos o marker `.descargado` = SKIP (también si wav/marker aparece tras status/antes/durante DL); descarga solo COMPLETE sin marker; marker solo tras RIFF doble + sha256 staging/final + sha256 de manifest OK (`manifest_checked>0` y `manifest_sha_ok is True`); staging reanudable (parcial no se borra); timeout DL 3600, `--page-size 200`.
- Loops al arranque (pgrep exacto): vigilante único pid 1900 (`x-kaggle-vigilante.py`), repush único pid 2163 (`bash x-repush-loop.sh`). No duplicados, no parados.
- Watch lanzado desacoplado con `setsid`: pid 227741, inicio 05:27:41 MST, 3 barridos Y4+X28=32 en ~0/10/20 min.

## Barridos (evidencia: `do2-watch.log`, `do2-download-{1,2,3}.log/.json`)
| Barrido | Inicio–fin MST (watch / download) | rc | SKIP marker | SKIP 18wav | NO_COMPLETE (QUEUED) | Descargas reales (MOVIDO) | Conteo antes→después |
|---|---|---|---|---|---|---|---|
| 1 | 05:27:41–05:30:16 / 05:27:51–05:30:15 | 0 | 3 (Y cpu/cpu2/tpu) | 21 | 8 (7 x-gpu + y-gpu, `SDK status QUEUED {}`) | 0 | wav 894→894, bytes 975584980→975584980, RIFF 894, markers 34→34, .part 0, espera 1→1 |
| 2 | 05:38:18–05:41:17 / 05:38:31–05:41:16 | 0 | 3 (Y cpu/cpu2/tpu) | 21 | 8 (7 x-gpu + y-gpu, QUEUED) | 0 | wav 894→894, bytes 975584980→975584980, RIFF 894, markers 34→34, .part 0, espera 1→1 |
| 3 | 05:48:19–05:50:13 / 05:48:28–05:50:12 | 0 | 4 (Y cpu/cpu2/tpu + pabloalboreda x-cpu) | 20 | 8 (7 x-gpu + y-gpu, QUEUED) | 0 | wav 894→894, bytes 975584980→975584980, RIFF 894, markers 35→34, .part 0, espera 1→0 |

- `DO2_WATCH fin` 05:50:13 MST, elapsed 22 min, markers 34. Watch ya no corre (pgrep exacto solo vigilante/repush).
- Descargas reales DO2: **0** en los 3 barridos; duplicados: **0**. Ningún candidato llegó COMPLETE sin marker/18wav: los 24 no-gpu ya estaban en destino y los 8 gpu dieron QUEUED en los 3 barridos. Sin DL no se creó `do2-staging`.
- Nota espera/marker (ciclo vigilante/repush, no DO2): a las 05:27:00 espera=0/markers=34; en el barrido 1 ya espera=1 (`pabloalboreda-voicebox-x-cpu/.espera-descarga`). Antes del barrido 3 el vigilante restauró su marker (markers 35, SKIP_marker en barrido 3) y durante el barrido 3 el repush lo consumió junto con la espera (markers 35→34, espera 1→0; al cierre ese destino no tiene `.descargado` ni `.espera-descarga`, sus 18 wav intactos). DO2 no descargó ni duplicó nada ahí.

## Conteo final (doble lectura independiente, 05:51:24 MST)
- Lectura 1 y 2 idénticas: wav **894**, bytes 975584980, RIFF/WAVE **894/894**, markers 34, `.part` 0, espera 0, wav 0B: 0.
- Delta vs baseline DO: wav +0, bytes +0, markers 34→34, `.part` 0→0, espera 0→0.

## Loops al cierre
- Vigilante: 1 único, pid 1900 vivo. Repush: 1 único, pid 2163 vivo. Watch DO2: terminado. Ningún loop duplicado ni parado por DO2; ningún relanzamiento necesario. Cero push directo; oleadas solo vía repush existente bajo lock. Sin push a GitHub por DO2 (cierre DO del coordinador).
