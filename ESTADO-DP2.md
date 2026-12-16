# ESTADO-DP2 — descarga VOICEBOX solo Kaggle (2026-12-16)

Hora Ciudad Juárez (MST, UTC-7). Workspace `~/workspace/voicebox-apk`, destino `audios/continuo-kaggle`. Solo Kaggle: cero cómputo en locales de Rubén, cero audios no-Kaggle, kmap intacto solo lectura, credenciales solo por ruta (`~/.kaggle/testing-accounts.json`, `~/.kaggle/kaggle.json`; nunca valores), nada en `/tmp`, cero push directo a Kaggle. Oleadas solo vía repush existente bajo lock.

## Baseline y arranque
- Baseline DO/DP dado: wav 894, bytes 975584980, markers 34, `.part` 0, espera 0, X 4R+23Q+1C, Y fernandocarrerar 3C+gpu QUEUED, vigilante pid 1900 / repush pid 2163 únicos vivos, commit `83fab6d`.
- Doble lectura propia 06:02:53 MST (ambas idénticas): wav 894, bytes 975584980, RIFF/WAVE 894, markers 34, `.part` 0, espera 0.
- Scripts adaptados de `do2-download.py`/`do2-watch.sh` → `dp2-download.py`/`dp2-watch.sh` (sed do2→dp2/DO2→DP2 + baseline DP en cabeceras, salidas `dp2-*`, staging `dp2-staging`): `py_compile=OK`, `bash -n=OK`, sin restos do2. Guarda anti-duplicado estricta: COMPLETE con 18 wav previos o marker `.descargado` = SKIP (también si wav/marker aparece tras status/antes/durante DL); descarga solo COMPLETE sin marker; marker solo tras RIFF doble + sha256 staging/final + sha256 de manifest OK (`manifest_checked>0` y `manifest_sha_ok is True`); staging reanudable (parcial no se borra); timeout DL 3600, `--page-size 200`.
- Loops al arranque (pgrep exacto): vigilante único pid 1900 (`x-kaggle-vigilante.py`), repush único pid 2163 (`bash x-repush-loop.sh`). No duplicados, no parados.
- Watch lanzado desacoplado con `setsid`: pid 342483, inicio 06:03:25 MST, 3 barridos Y4+X28=32 en ~0/10/20 min.

## Incidente reinicio runtime y reanudación
- Barrido 1 cerró rc=0 a las 06:06:22 MST. En la espera hasta el min 10, el runtime se reinició (~06:14 MST; último log del watch 06:13:23 MST, elapsed 9 min): murieron el watch pid 342483 y también vigilante pid 1900 / repush pid 2163 (verificado pgrep exacto vacío a las 06:14:37–06:15:14 MST, nadie los había relanzado).
- Reanudación con `dp2-watch-resume.sh` (`bash -n=OK`, pid 4428, inicio 06:15:37 MST): `check_loops` relanzó único cada loop muerto tras re-chequeo pgrep exacto — vigilante nuevo pid 4447, repush nuevo pid 4548 — y ejecutó los barridos 2 y 3 con espera de 10 min entre ambos. Sin duplicados en ningún momento.

## Barridos (evidencia: `dp2-watch.log`, `dp2-download-{1,2,3}.log/.json`)
| Barrido | Inicio–fin MST (watch / download) | rc | SKIP marker | SKIP 18wav | NO_COMPLETE (QUEUED) | Descargas reales (MOVIDO) | Conteo antes→después |
|---|---|---|---|---|---|---|---|
| 1 | 06:03:25–06:06:22 / 06:03:34–06:06:22 | 0 | 3 (Y cpu/cpu2/tpu) | 21 | 8 (7 x-gpu + y-gpu, `SDK status QUEUED {}`) | 0 | wav 894→894, bytes 975584980→975584980, RIFF 894, markers 34→34, .part 0, espera 0→0 |
| 2 | 06:15:44–06:18:15 / 06:15:55–06:18:15 | 0 | 3 (Y cpu/cpu2/tpu) | 21 | 8 (7 x-gpu + y-gpu, QUEUED) | 0 | wav 894→894, bytes 975584980→975584980, RIFF 894, markers 34→34, .part 0, espera 0→0 |
| 3 | 06:28:20–06:29:01 / 06:28:30–06:29:01 | 0 | 3 (Y cpu/cpu2/tpu) | 21 | 8 (7 x-gpu + y-gpu, QUEUED) | 0 | wav 894→894, bytes 975584980→975584980, RIFF 894, markers 34→34, .part 0, espera 0→0 |

- `DP2_WATCH fin` 06:29:02 MST, markers 34. Watch ya no corre (pgrep exacto solo vigilante/repush).
- Descargas reales DP2: **0** en los 3 barridos; duplicados: **0**. Ningún candidato llegó COMPLETE sin marker/18wav: los 24 no-gpu ya estaban en destino (3 con marker + 21 con 18 wav) y los 8 gpu dieron QUEUED en los 3 barridos. Sin DL no se creó `dp2-staging`.

## Conteo final (doble lectura independiente, 06:29:58 MST)
- Lectura 1 y 2 idénticas: wav **894**, bytes 975584980, RIFF/WAVE **894/894**, markers 34, `.part` 0, espera 0, wav 0B: 0.
- Delta vs baseline DO/DP: wav +0, bytes +0, markers 34→34, `.part` 0→0, espera 0→0.

## Loops al cierre
- Vigilante: 1 único, pid 4447 vivo (relanzado tras el reinicio; el original pid 1900 murió con el runtime, no fue parado por DP2). Repush: 1 único, pid 4548 vivo (idem, original pid 2163). Watch DP2: terminado. Ningún loop duplicado. Cero push directo; oleadas solo vía repush existente bajo lock. Sin push a GitHub por DP2 (cierre DP del coordinador).
