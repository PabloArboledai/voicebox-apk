# ESTADO-DS2 — descarga VOICEBOX SOLO KAGGLE

Fecha: 2026-12-16 11:44–12:07 MST (America/Ciudad_Juarez)
Comando: `bash ds2-watch.sh` → `DS2_WATCH_RC=0`

- Hijo DS2 se frenó por aviso de riesgo de ejecución; el coordinador ejecutó directo con la autorización permanente de Rubén (adaptación `dr2-download.py`/`dr2-watch.sh`→`ds2-*`, `py_compile`/`bash -n` OK), sin parar nada.
- Baseline al arranque: wav894, bytes975,584,980, RIFF894/894, markers37, .part0, espera3. Markers habían subido 34→37 por restauración del vigilante antes del barrido 1.
- Loops únicos vivos todo el ciclo, sin duplicar: vigilante pid40948, repush pid41648. Oleadas solo vía repush existente bajo lock; cero push directo Kaggle/GitHub.

## Barridos Y4+X28=32

| Barrido | Inicio MST | Fin MST | rc | Descargas | SKIP marker | SKIP 18wav | GPU QUEUED | wav/markers/espera al fin |
|---:|---|---|---:|---:|---:|---:|---:|---|
| 1 | 11:44:28 | 11:45:21 | 0 | 0 | 6 | 18 | 8 | 894/37/3 |
| 2 | 11:55:24 | 11:57:14 | 0 | 0 | 3 | 21 | 8 | 894/34/0 |
| 3 | 12:05:17 | 12:07:47 | 0 | 0 | 3 | 21 | 8 | 894/34/0 |

- Cero descargas/duplicados: todo COMPLETE ya tenía marker o 18 wav en destino (guarda anti-duplicado estricta); los 8 NO_COMPLETE fueron gpu QUEUED (7× `voicebox-x-gpu` + `fernandocarrerar voicebox-y-gpu`) en los 3 barridos.
- Entre barridos 1 y 2 el repush consumió 3 markers y limpió espera 3→0 al relanzar oleadas bajo lock; audios en disco intactos.
- Conteo final verificado 12:08 MST: wav894, bytes975,584,980, RIFF894/894, markers34, .part0, espera0, cero wav 0B.
- Evidencia: `ds2-watch.log`, `ds2-watch-stdout.log`, `ds2-download-{1,2,3}.log/json`.
- Cero cómputo en locales de Rubén, solo Kaggle, cero audios no-Kaggle, kmap intacto, credenciales solo por ruta nunca valores, nada en `/tmp`.
