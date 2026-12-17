# ESTADO-DT2 — descarga VOICEBOX SOLO KAGGLE

Fecha: 2026-12-16 16:53–17:14 MST (America/Ciudad_Juarez)
Comando: `bash dt2-watch.sh` → `DT2_WATCH_RC=0`

- Adaptación por `sed` (`ds2→dt2`, `DS2→DT2`) de `ds2-download.py`→`dt2-download.py` y `ds2-watch.sh`→`dt2-watch.sh`, con cabeceras actualizadas al baseline DT; `python3 -m py_compile dt2-download.py` OK y `bash -n dt2-watch.sh` OK, sin restos `ds2/DS2`.
- Baseline al adaptar (16:52 MST): wav894, bytes975,584,980, RIFF894/894, markers34, .part0, espera7 (al inicio DT constaban markers36/espera4; fluctúa por vigilante/repush).
- Loops únicos vivos todo el ciclo, sin duplicar ni parar: vigilante pid6242, repush pid6754 (verificados en cada barrido y al cierre 17:14 MST). Oleadas solo vía repush existente bajo lock; cero push directo Kaggle/GitHub desde DT2.
- Guarda anti-duplicado estricta activa: SKIP si marker `.descargado` o 18 wav previos en destino (antes de consultar status), y SKIP si marker/wav aparece tras status, antes o durante una descarga. Descarga solo COMPLETE sin marker, a staging `dt2-staging`, con marker solo tras RIFF doble + sha256 staging/final + sha256 manifest OK (`manifest_checked>0` y `manifest_sha_ok=True`).

## Barridos Y4+X28=32

| Barrido | Inicio MST | Fin MST | rc | Descargas DT2 | SKIP marker | SKIP 18wav | GPU QUEUED (NO_COMPLETE) | wav/markers/espera al fin |
|---:|---|---|---:|---:|---:|---:|---:|---|
| 1 | 16:53:44 | 16:54:52 | 0 | 0 | 3 | 21 | 8 | 894/35/11 |
| 2 | 17:03:54 | 17:04:44 | 0 | 0 | 11 | 13 | 8 | 894/42/11 |
| 3 | 17:13:45 | 17:14:23 | 0 | 0 | 16 | 8 | 8 | 894/47/11 |

- Cero descargas y cero duplicados de DT2: en los 3 barridos ningún candidato llegó a descarga (`dl_rc` ausente en los 96 registros; ni siquiera se creó `dt2-staging`). Todo candidato no-GPU ya tenía marker o 18 wav en destino; los 8 NO_COMPLETE de cada barrido fueron GPU QUEUED por SDK (7× `voicebox-x-gpu` + `fernandocarrerar voicebox-y-gpu`).
- Los markers subieron 34→47 durante el ciclo por el vigilante existente (restauración/escritura de markers sobre destinos que ya tenían sus 18 wav), no por descargas DT2; el conteo de wav y bytes no cambió en ningún barrido.
- Conteo final verificado 17:14 MST: wav894, bytes975,584,980, RIFF894/894, markers47, .part0, espera11, cero wav 0B.
- Evidencia: `dt2-watch.log`, `dt2-watch-stdout.log`, `dt2-download-{1,2,3}.log/json`, `dt2-download.py`, `dt2-watch.sh`.
- Cero cómputo en locales de Rubén, solo Kaggle, cero audios no-Kaggle, kmap intacto, credenciales solo por ruta (`~/.kaggle/testing-accounts.json`, `~/.kaggle/kaggle.json`) nunca valores, nada en `/tmp`.
