# DF1 censo VOICEBOX SOLO KAGGLE — 00:15-00:23 MST Dec 16

## Resumen
- **75/75 targets ok, restantes_exc 0, quota_ok 8/8, rc=0.** Solo lectura Kaggle: W28+X28 en 7 cuentas testing + Y4 en fernandocarrerar + kmap7 solo lectura + cuota GPU/TPU en 8 cuentas (=75).
- **W 21 COMPLETE + 7 QUEUED** (sin cambio vs DE1). Patrón por cuenta: w-cpu COMPLETE, w-cpu2 COMPLETE, w-gpu QUEUED, w-tpu COMPLETE.
- **X 11 RUNNING + 17 QUEUED + 0 COMPLETE** (mismo conteo que DE1, con rotación interna). **2 cambios, ambos en X:** `desintel/voicebox-x-tpu` QUEUED→RUNNING, `miguelmartinez119/voicebox-x-cpu` RUNNING→QUEUED.
- **Y fernandocarrerar:** y-cpu RUNNING, y-cpu2 RUNNING, y-gpu QUEUED, y-tpu RUNNING (sin cambio vs DE1).
- **kmap** `kmap-gateway-qwen2-5-0-5b`: **7 ERROR**, solo lectura status, nunca tocado/cancelado (sin cambio vs DE1).
- **Cuota quemada en 8/8:** GPU used 0s / total 21600s (saldo 21600s = 6 h), TPU used 0s / total 72000s (saldo 72000s = 20 h), reserved 0s/0s, refresh 2026-12-19T00:00:00.000Z (sin cambio vs DE1).
- wav continuo-kaggle: 840 (diff vs DE1 0; conteo local de referencia del script, cero cómputo locales Rubén).
- **Novedad real: solo rotación X** — sube a RUNNING el x-tpu de desintel y baja a QUEUED el x-cpu de miguelmartinez119; conteo X idéntico (11R+17Q+0C), sin COMPLETE nuevos, resto idéntico a DE1 en W, Y, kmap, cuota y wav.

## Tabla cuenta / cuota quemada / saldo
| Cuenta | GPU quemada/reserved/total (saldo) | TPU quemada/reserved/total (saldo) | Refresh | W (cpu/cpu2/gpu/tpu) | X (cpu/cpu2/gpu/tpu) / Y | kmap |
|---|---|---|---|---|---|---|
| fernandocarrerar | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | — | Y: RUNNING/RUNNING/QUEUED/RUNNING | — |
| desintel | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | Q/R/Q/R | ERROR |
| descargaintelectual | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | R/R/Q/Q | ERROR |
| felipeoctavi0 | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | R/R/Q/Q | ERROR |
| eduardolicatero | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | Q/R/Q/Q | ERROR |
| miguelmartinez119 | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | Q/R/Q/Q | ERROR |
| pabloalboreda | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | R/R/Q/Q | ERROR |
| descargaintelectual7 | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | Q/R/Q/Q | ERROR |

C=COMPLETE, R=RUNNING, Q=QUEUED. Orden cpu/cpu2/gpu/tpu. Saldo = total − used − reserved.

## Diff vs DE1 (baseline: W21C+7Q, X11R+17Q+0C, Y cpu/cpu2/tpu RUNNING gpu QUEUED, kmap 7ERROR, cuota GPU 0s/21600s TPU 0s/72000s en 8, refresh 2026-12-19, wav840)
- Kernels: **2 cambios** (`DIFF_VS_DE1 [["desintel","voicebox-x-tpu","QUEUED","RUNNING"],["miguelmartinez119","voicebox-x-cpu","RUNNING","QUEUED"]]`). W, Y y kmap idénticos a DE1. **X COMPLETE vigentes: 0.**
- Cuota: **sin cambios** en las 8 cuentas (GPU 0s/21600s saldo 21600s, TPU 0s/72000s saldo 72000s, reserved 0, refresh 2026-12-19; `DIFF_CUOTA_VS_DE1 []`).
- wav diff vs DE1: 0 (840).

## Ejecución / evidencia
- Script: `df1-censo.py` adaptado de `de1-censo.py` (renombres de1→df1, DE1→DF1, dc1→de1, DC1→DE1 con placeholders; baseline corregida a DE1 23:39-23:47 MST Dec15, X11R+17Q+0C; salida `df1-censo.json`, `DF1_RESUME`, diff vs `de1-censo.json`); `py_compile` OK. Credenciales solo por ruta: `~/.kaggle/testing-accounts.json` (idx0-6) y `~/.kaggle/kaggle.json` (principal); valores nunca impresos, errores saneados.
- Corrida con `~/.venv-kaggle/bin/python`: ts_utc 2026-12-16T07:15:09Z (00:15 MST), RONDA 1 targets=75; la primera invocación fue cortada por timeout de la herramienta a los ~180 s con 30 targets ya guardados en el JSON incremental, y se reanudó con `DF1_RESUME=1` a las 00:19 MST (45 targets restantes, sin repetir los ok), fin 00:23 MST, **rc=0**, restantes_exc 0 (`df1-censo.log`, `df1-censo.json`). Sin push/cancel/descarga en este censo; cero locales; nada en /tmp; no se duplicó vigilante/repush; sin push a Kaggle ni GitHub.
- kmap solo lectura, nunca tocado/cancelado.
- Relevo DF2: sin COMPLETE X/Y nuevos; vigilar próximos COMPLETE entre los 11 X RUNNING (incl. el x-tpu de desintel recién subido) y Y cpu/cpu2/tpu.
