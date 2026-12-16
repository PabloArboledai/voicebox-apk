# ESTADO-DM2 — descarga VOICEBOX solo Kaggle (2026-12-16)

Hora Ciudad Juárez (MST, UTC-7). Workspace `~/workspace/voicebox-apk`, destino `audios/continuo-kaggle`. Solo Kaggle: cero locales de Rubén, cero audios no-Kaggle, kmap intacto, credenciales solo por ruta (nunca valores), nada en `/tmp`, sin push directo a Kaggle, sin push a GitHub. Oleadas solo por el repush existente bajo lock.

## Baseline y arranque
- Baseline doble lectura 04:23:40 y 04:23:42 MST: wav 894, bytes 975584980, markers `.descargado` 34, `.part` 0, `.espera-descarga` 1. Exacto al baseline DL dado (X 1R+26Q+1C, Y 3C+gpu QUEUED según censo previo).
- Scripts adaptados `dm2-download.py` / `dm2-watch.sh`: `py_compile=OK`, `bash -n=OK`. Descarga solo COMPLETE sin marker, anti-duplicado estricta (18 wav o marker = SKIP), timeout DL 3600, `--page-size 200`, staging `dm2-staging`, marker solo tras RIFF doble + sha256 staging/final + sha256 de manifest OK.
- Loops al arranque (pgrep exacto): vigilante único pid 1900 (`x-kaggle-vigilante.py`), repush único pid 2163 (`bash x-repush-loop.sh`). No duplicados, no parados.
- Watch lanzado desacoplado con `setsid`: pid 26997, inicio 04:23:59 MST, 3 barridos Y4+X28=32 en ~0/10/20 min.

## Barridos (evidencia: `dm2-watch.log`, `dm2-download-{1,2,3}.log/.json`)
| Barrido | Inicio–fin MST | rc | SKIP marker | SKIP 18wav | QUEUED (status) | COMPLETE | Descargas reales (MOVIDO) | Conteo antes→después |
|---|---|---|---|---|---|---|---|---|
| 1 | 04:23:59–04:25:41 | 0 | 3 (Y cpu/cpu2/tpu) | 21 | 8 (7 x-gpu + y-gpu) | 0 | 0 | wav 894→894, bytes 975584980→975584980, markers 34→34, .part 0, espera 1, RIFF 894 |
| 2 | 04:34:43–04:35:32 | 0 | 4 (Y cpu/cpu2/tpu + desintel x-tpu) | 20 | 8 (7 x-gpu + y-gpu) | 0 | 0 | wav 894→894, bytes 975584980→975584980, markers 35→35, .part 0, espera 1, RIFF 894 |
| 3 | 04:44:36–04:46:40 | 0 | 3 (Y cpu/cpu2/tpu) | 21 | 8 (7 x-gpu + y-gpu) | 0 | 0 | wav 894→894, bytes 975584980→975584980, markers 34→34, .part 0, espera 0, RIFF 894 |

- `DM2_WATCH fin` 04:46:40 MST, elapsed 22 min, markers 34. Watch ya no corre (pgrep exacto = 0).
- Descargas reales DM2: **0** en los 3 barridos. Ningún candidato llegó COMPLETE sin marker/18wav: los 24 no-gpu ya estaban en destino (SKIP anti-duplicado) y los 8 gpu (7 x-gpu + y-gpu) dieron `SDK status QUEUED {}` en los 3 barridos. Sin DL no se creó `dm2-staging`.
- Movimiento ajeno a DM2 durante la ventana (ciclo del vigilante, sin wav nuevos): markers 34→35 entre barrido 1 y 2 (marker restaurado `desintel-voicebox-x-tpu/.descargado`, mtime 04:28:56 MST), de vuelta a 34 hacia 04:41 MST, y `.espera-descarga` 1→0 antes del barrido 3. Wav/bytes/RIFF no cambiaron en ningún momento.

## Conteo final (doble lectura independiente)
- Lectura 1 (04:47:25 MST): wav 894, bytes 975584980, RIFF/WAVE 894, markers 34, `.part` 0, espera 0.
- Lectura 2 (04:47:32 MST): wav 894, bytes 975584980, RIFF/WAVE 894, markers 34, `.part` 0, espera 0.
- Delta vs baseline: wav +0, bytes +0, markers 34→34, `.part` 0→0, espera 1→0 (ciclo vigilante).

## Loops al cierre
- Vigilante: 1 único, pid 1900 vivo. Repush: 1 único, pid 2163 vivo. Watch DM2: terminado. Ningún loop duplicado ni parado por DM2; ningún relanzamiento necesario.
