# DC1 censo VOICEBOX SOLO KAGGLE — 23:06-23:11 MST Dec 15

## Resumen
- **75/75 targets ok, restantes_exc 0, quota_ok 8/8, rc=0.** Solo lectura Kaggle: W28+X28 en 7 cuentas testing + Y4 en fernandocarrerar + kmap7 solo lectura + cuota GPU/TPU en 8 cuentas (=75).
- **W 21 COMPLETE + 7 QUEUED** (sin cambio vs DB1). Patrón por cuenta: w-cpu COMPLETE, w-cpu2 COMPLETE, w-gpu QUEUED, w-tpu COMPLETE.
- **X 11 RUNNING + 15 QUEUED + 2 COMPLETE** (vs DB1 13R+15Q+0C). **2 COMPLETE nuevos: `miguelmartinez119/voicebox-x-tpu` y `descargaintelectual7/voicebox-x-tpu`, ambos RUNNING→COMPLETE.**
- **Y fernandocarrerar:** y-cpu RUNNING, y-cpu2 RUNNING, y-gpu QUEUED, y-tpu RUNNING (sin cambio vs DB1).
- **kmap** `kmap-gateway-qwen2-5-0-5b`: **7 ERROR**, solo lectura status, nunca tocado/cancelado (sin cambio vs DB1).
- **Cuota quemada en 8/8:** GPU used 0s / total 21600s (saldo 21600s = 6 h), TPU used 0s / total 72000s (saldo 72000s = 20 h), reserved 0s/0s, refresh 2026-12-19T00:00:00.000Z (sin cambio vs DB1).
- wav continuo-kaggle: 840 (diff vs DB1 0; conteo local de referencia del script, cero cómputo locales Rubén).
- **Novedad real: 2 COMPLETE X nuevos (x-tpu en miguelmartinez119 y descargaintelectual7).** Resto idéntico a DB1 en W, Y, kmap, cuota y wav.

## Tabla cuenta / cuota quemada / saldo
| Cuenta | GPU quemada/reserved/total (saldo) | TPU quemada/reserved/total (saldo) | Refresh | W (cpu/cpu2/gpu/tpu) | X (cpu/cpu2/gpu/tpu) / Y | kmap |
|---|---|---|---|---|---|---|
| fernandocarrerar | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | — | Y: RUNNING/RUNNING/QUEUED/RUNNING | — |
| desintel | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | Q/R/Q/Q | ERROR |
| descargaintelectual | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | R/R/Q/R | ERROR |
| felipeoctavi0 | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | R/R/Q/Q | ERROR |
| eduardolicatero | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | Q/R/Q/Q | ERROR |
| miguelmartinez119 | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | R/R/Q/C | ERROR |
| pabloalboreda | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | Q/R/Q/Q | ERROR |
| descargaintelectual7 | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | Q/R/Q/C | ERROR |

C=COMPLETE, R=RUNNING, Q=QUEUED. Orden cpu/cpu2/gpu/tpu. Saldo = total − used − reserved.

## Diff vs DB1 (baseline: W21C+7Q, X13R+15Q+0C, Y cpu/cpu2/tpu RUNNING gpu QUEUED, kmap 7ERROR, cuota GPU 0s/21600s TPU 0s/72000s en 8, refresh 2026-12-19, wav840, docs 4c22e5d)
- Kernels: **2 cambios** (`DIFF_VS_DB1 [["miguelmartinez119","voicebox-x-tpu","RUNNING","COMPLETE"],["descargaintelectual7","voicebox-x-tpu","RUNNING","COMPLETE"]]`). W, Y y kmap idénticos a DB1. **X COMPLETE vigentes: 2** (descargables en relevo siguiente; este censo es solo lectura, sin descarga).
- Cuota: **sin cambios** en las 8 cuentas (GPU 0s/21600s saldo 21600s, TPU 0s/72000s saldo 72000s, reserved 0, refresh 2026-12-19; `DIFF_CUOTA_VS_DB1 []`).
- wav diff vs DB1: 0 (840).

## Ejecución / evidencia
- Script: `dc1-censo.py` adaptado de `db1-censo.py` por sed (db1→dc1, DB1→DC1, da1→db1, DA1→DB1 con placeholders para no doble-transformar; diff revisado: solo renombres + baseline DB corregida a DB1 22:39-22:44 MST Dec15, X13R+15Q+0C, docs4c22e5d; salida `dc1-censo.json`, `DC1_RESUME`, diff vs `db1-censo.json`). Credenciales solo por ruta: `~/.kaggle/testing-accounts.json` (idx0-6) y `~/.kaggle/kaggle.json` (principal); valores nunca impresos, errores saneados.
- Corrida con `~/.venv-kaggle/bin/python`: ts_utc 2026-12-16T06:06:00Z (23:06 MST), RONDA 1 targets=75; la primera corrida la cortó el timeout de herramienta (180 s) con 60/75 guardados en `dc1-censo.json`, se reanudó con `DC1_RESUME=1` (resume_ts_utc 2026-12-16T06:10:12Z, 23:10 MST; RONDA 1 targets=15, RONDA 2 targets=0, 59.2 s), fin 23:11 MST, **rc=0**, restantes_exc 0 (`dc1-censo.log`, `dc1-censo.json`). Sin push/cancel/descarga en este censo; cero locales; nada en /tmp; no se duplicó vigilante/repush; sin push a Kaggle ni GitHub.
- kmap solo lectura, nunca tocado/cancelado.
- Relevo DC2: 2 COMPLETE X nuevos descargables (`miguelmartinez119/voicebox-x-tpu`, `descargaintelectual7/voicebox-x-tpu`).
