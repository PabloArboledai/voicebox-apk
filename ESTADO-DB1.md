# DB1 censo VOICEBOX SOLO KAGGLE — 22:39-22:44 MST Dec 15

## Resumen
- **75/75 targets ok, restantes_exc 0, quota_ok 8/8, rc=0.** Solo lectura Kaggle: W28+X28 en 7 cuentas testing + Y4 en fernandocarrerar + kmap7 solo lectura + cuota GPU/TPU en 8 cuentas (=75).
- **W 21 COMPLETE + 7 QUEUED** (sin cambio vs DA1). Patrón por cuenta: w-cpu COMPLETE, w-cpu2 COMPLETE, w-gpu QUEUED, w-tpu COMPLETE.
- **X 13 RUNNING + 15 QUEUED + 0 COMPLETE** (sin cambio vs DA1). **0 COMPLETE nuevos.**
- **Y fernandocarrerar:** y-cpu RUNNING, y-cpu2 RUNNING, y-gpu QUEUED, y-tpu RUNNING (sin cambio vs DA1).
- **kmap** `kmap-gateway-qwen2-5-0-5b`: **7 ERROR**, solo lectura status, nunca tocado/cancelado (sin cambio vs DA1).
- **Cuota quemada en 8/8:** GPU used 0s / total 21600s (saldo 21600s = 6 h), TPU used 0s / total 72000s (saldo 72000s = 20 h), reserved 0s/0s, refresh 2026-12-19T00:00:00.000Z (sin cambio vs DA1).
- wav continuo-kaggle: 840 (diff vs DA1 0; conteo local de referencia del script, cero cómputo locales Rubén).
- **Novedad real: ninguna.** Estado idéntico a DA1 en kernels, kmap, cuota y wav.

## Tabla cuenta / cuota quemada / saldo
| Cuenta | GPU quemada/reserved/total (saldo) | TPU quemada/reserved/total (saldo) | Refresh | W (cpu/cpu2/gpu/tpu) | X (cpu/cpu2/gpu/tpu) / Y | kmap |
|---|---|---|---|---|---|---|
| fernandocarrerar | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | — | Y: RUNNING/RUNNING/QUEUED/RUNNING | — |
| desintel | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | Q/R/Q/Q | ERROR |
| descargaintelectual | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | R/R/Q/R | ERROR |
| felipeoctavi0 | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | R/R/Q/Q | ERROR |
| eduardolicatero | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | Q/R/Q/Q | ERROR |
| miguelmartinez119 | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | R/R/Q/R | ERROR |
| pabloalboreda | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | Q/R/Q/Q | ERROR |
| descargaintelectual7 | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | Q/R/Q/R | ERROR |

C=COMPLETE, R=RUNNING, Q=QUEUED. Orden cpu/cpu2/gpu/tpu. Saldo = total − used − reserved.

## Diff vs DA1 (baseline: W21C+7Q, X13R+15Q+0C, Y cpu/cpu2/tpu RUNNING gpu QUEUED, kmap 7ERROR, cuota GPU 0s/21600s TPU 0s/72000s en 8, refresh 2026-12-19, docs 2fb3467)
- Kernels: **0 cambios** (`DIFF_VS_DA1 []`). W, X, Y y kmap idénticos a DA1. **X/Y COMPLETE vigentes: 0** (ningún COMPLETE nuevo descargable en X/Y en este censo).
- Cuota: **sin cambios** en las 8 cuentas (GPU 0s/21600s saldo 21600s, TPU 0s/72000s saldo 72000s, reserved 0, refresh 2026-12-19; `DIFF_CUOTA_VS_DA1 []`).
- wav diff vs DA1: 0 (840).

## Ejecución / evidencia
- Script: `db1-censo.py` adaptado de `da1-censo.py` por sed (da1→db1, DA1→DB1, cz1→da1, CZ→DA con placeholders para no doble-transformar; diff revisado: solo renombres + baseline DA corregida a DA1 22:09-22:14 MST Dec15, X13R+15Q+0C, docs2fb3467; salida `db1-censo.json`, `DB1_RESUME`, diff vs `da1-censo.json`). Credenciales solo por ruta: `~/.kaggle/testing-accounts.json` (idx0-6) y `~/.kaggle/kaggle.json` (principal); valores nunca impresos, errores saneados.
- Corrida con `~/.venv-kaggle/bin/python`: ts_utc 2026-12-16T05:39:51Z (22:39 MST), RONDA 1 targets=75, RONDA 2 targets=0, duración 269.9 s, fin 22:44 MST, **rc=0**, restantes_exc 0 (`db1-censo.log`, `db1-censo.json`). Sin push/cancel/descarga en este censo; cero locales; nada en /tmp; no se duplicó vigilante/repush; sin push a Kaggle ni GitHub.
- kmap solo lectura, nunca tocado/cancelado.
- Relevo DB2: 0 COMPLETE X/Y nuevos en este censo.
