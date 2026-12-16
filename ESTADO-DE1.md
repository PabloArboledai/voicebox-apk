# DE1 censo VOICEBOX SOLO KAGGLE — 23:39-23:47 MST Dec 15

## Resumen
- **75/75 targets ok, restantes_exc 0, quota_ok 8/8, rc=0.** Solo lectura Kaggle: W28+X28 en 7 cuentas testing + Y4 en fernandocarrerar + kmap7 solo lectura + cuota GPU/TPU en 8 cuentas (=75).
- **W 21 COMPLETE + 7 QUEUED** (sin cambio vs DC1). Patrón por cuenta: w-cpu COMPLETE, w-cpu2 COMPLETE, w-gpu QUEUED, w-tpu COMPLETE.
- **X 11 RUNNING + 17 QUEUED + 0 COMPLETE** (vs DC1 11R+15Q+2C). **4 cambios, todos en X:** `descargaintelectual/voicebox-x-tpu` RUNNING→QUEUED, `miguelmartinez119/voicebox-x-tpu` COMPLETE→QUEUED, `descargaintelectual7/voicebox-x-tpu` COMPLETE→QUEUED, `pabloalboreda/voicebox-x-cpu` QUEUED→RUNNING. Los 2 COMPLETE X de DC1 ya no están COMPLETE (re-encolados; este censo es solo lectura, sin push/cancel/descarga, no los tocó).
- **Y fernandocarrerar:** y-cpu RUNNING, y-cpu2 RUNNING, y-gpu QUEUED, y-tpu RUNNING (sin cambio vs DC1).
- **kmap** `kmap-gateway-qwen2-5-0-5b`: **7 ERROR**, solo lectura status, nunca tocado/cancelado (sin cambio vs DC1).
- **Cuota quemada en 8/8:** GPU used 0s / total 21600s (saldo 21600s = 6 h), TPU used 0s / total 72000s (saldo 72000s = 20 h), reserved 0s/0s, refresh 2026-12-19T00:00:00.000Z (sin cambio vs DC1).
- wav continuo-kaggle: 840 (diff vs DC1 0; conteo local de referencia del script, cero cómputo locales Rubén).
- **Novedad real: X pasa a 11R+17Q+0C** — los 2 x-tpu COMPLETE de DC1 (miguelmartinez119, descargaintelectual7) volvieron a QUEUED, el x-tpu de descargaintelectual bajó RUNNING→QUEUED y el x-cpu de pabloalboreda subió QUEUED→RUNNING. Resto idéntico a DC1 en W, Y, kmap, cuota y wav.

## Tabla cuenta / cuota quemada / saldo
| Cuenta | GPU quemada/reserved/total (saldo) | TPU quemada/reserved/total (saldo) | Refresh | W (cpu/cpu2/gpu/tpu) | X (cpu/cpu2/gpu/tpu) / Y | kmap |
|---|---|---|---|---|---|---|
| fernandocarrerar | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | — | Y: RUNNING/RUNNING/QUEUED/RUNNING | — |
| desintel | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | Q/R/Q/Q | ERROR |
| descargaintelectual | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | R/R/Q/Q | ERROR |
| felipeoctavi0 | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | R/R/Q/Q | ERROR |
| eduardolicatero | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | Q/R/Q/Q | ERROR |
| miguelmartinez119 | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | R/R/Q/Q | ERROR |
| pabloalboreda | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | R/R/Q/Q | ERROR |
| descargaintelectual7 | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | Q/R/Q/Q | ERROR |

C=COMPLETE, R=RUNNING, Q=QUEUED. Orden cpu/cpu2/gpu/tpu. Saldo = total − used − reserved.

## Diff vs DC1 (baseline: W21C+7Q, X11R+15Q+2C, Y cpu/cpu2/tpu RUNNING gpu QUEUED, kmap 7ERROR, cuota GPU 0s/21600s TPU 0s/72000s en 8, refresh 2026-12-19, wav840, docs 436f032)
- Kernels: **4 cambios** (`DIFF_VS_DC1 [["descargaintelectual","voicebox-x-tpu","RUNNING","QUEUED"],["miguelmartinez119","voicebox-x-tpu","COMPLETE","QUEUED"],["pabloalboreda","voicebox-x-cpu","QUEUED","RUNNING"],["descargaintelectual7","voicebox-x-tpu","COMPLETE","QUEUED"]]`). W, Y y kmap idénticos a DC1. **X COMPLETE vigentes: 0** (los 2 de DC1 ya no descargables como COMPLETE en este censo).
- Cuota: **sin cambios** en las 8 cuentas (GPU 0s/21600s saldo 21600s, TPU 0s/72000s saldo 72000s, reserved 0, refresh 2026-12-19; `DIFF_CUOTA_VS_DC1 []`).
- wav diff vs DC1: 0 (840).

## Ejecución / evidencia
- Script: `de1-censo.py` adaptado de `dc1-censo.py` (renombres dc1→de1, DC1→DE1, db1→dc1, DB1→DC1 con placeholders; baseline corregida a DC1 23:06-23:11 MST Dec15, X11R+15Q+2C, docs436f032; salida `de1-censo.json`, `DE1_RESUME`, diff vs `dc1-censo.json`). Credenciales solo por ruta: `~/.kaggle/testing-accounts.json` (idx0-6) y `~/.kaggle/kaggle.json` (principal); valores nunca impresos, errores saneados.
- Corrida con `~/.venv-kaggle/bin/python`: ts_utc 2026-12-16T06:39:17Z (23:39 MST), RONDA 1 targets=75, RONDA 2 targets=0, 463.2 s, fin 23:47 MST, **rc=0**, restantes_exc 0 (`de1-censo.log`, `de1-censo.json`). Sin push/cancel/descarga en este censo; cero locales; nada en /tmp; no se duplicó vigilante/repush; sin push a Kaggle ni GitHub.
- kmap solo lectura, nunca tocado/cancelado.
- Relevo DE2: sin COMPLETE X nuevos; vigilar si los x-tpu re-encolados (descargaintelectual, miguelmartinez119, descargaintelectual7) vuelven a RUNNING/COMPLETE.
