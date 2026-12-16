# DG1 censo VOICEBOX SOLO KAGGLE — 00:49-00:57 MST Dec 16

## Resumen
- **75/75 targets ok, restantes_exc 0, quota_ok 8/8, rc=0, duración 480,5 s.** Solo lectura Kaggle: W28+X28 en 7 cuentas testing + Y4 en fernandocarrerar + kmap7 solo lectura + cuota GPU/TPU en 8 cuentas (=75).
- **W 21 COMPLETE + 7 QUEUED** (sin cambio vs DF1). Patrón por cuenta: w-cpu COMPLETE, w-cpu2 COMPLETE, w-gpu QUEUED, w-tpu COMPLETE.
- **X 10 RUNNING + 17 QUEUED + 1 COMPLETE** (DF1: 11R+17Q+0C). **Primer X COMPLETE:** `descargaintelectual/voicebox-x-cpu` RUNNING→COMPLETE.
- **Y fernandocarrerar: 1 RUNNING + 2 COMPLETE + 1 QUEUED** — y-cpu RUNNING, y-cpu2 COMPLETE, y-gpu QUEUED, y-tpu COMPLETE (DF1: cpu/cpu2/tpu RUNNING, gpu QUEUED; **2 Y COMPLETE nuevos**).
- **kmap** `kmap-gateway-qwen2-5-0-5b`: **7 ERROR**, solo lectura status, nunca tocado/cancelado (sin cambio vs DF1).
- **Cuota quemada en 8/8:** GPU used 0s / total 21600s (saldo 21600s = 6 h), TPU used 0s / total 72000s (saldo 72000s = 20 h), reserved 0s/0s, refresh 2026-12-19T00:00:00.000Z (sin cambio vs DF1).
- wav continuo-kaggle: 840 (diff vs DF1 0; conteo local de referencia del script, cero cómputo locales Rubén).
- **Novedad real: 3 COMPLETE nuevos** — 1 X (`descargaintelectual/voicebox-x-cpu`) + 2 Y (`fernandocarrerar/voicebox-y-cpu2`, `fernandocarrerar/voicebox-y-tpu`); resto idéntico a DF1 en W, kmap, cuota y wav.

## Tabla cuenta / cuota quemada / saldo
| Cuenta | GPU quemada/reserved/total (saldo) | TPU quemada/reserved/total (saldo) | Refresh | W (cpu/cpu2/gpu/tpu) | X (cpu/cpu2/gpu/tpu) / Y | kmap |
|---|---|---|---|---|---|---|
| fernandocarrerar | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | — | Y: RUNNING/COMPLETE/QUEUED/COMPLETE | — |
| desintel | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | Q/R/Q/R | ERROR |
| descargaintelectual | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | C/R/Q/Q | ERROR |
| felipeoctavi0 | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | R/R/Q/Q | ERROR |
| eduardolicatero | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | Q/R/Q/Q | ERROR |
| miguelmartinez119 | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | Q/R/Q/Q | ERROR |
| pabloalboreda | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | R/R/Q/Q | ERROR |
| descargaintelectual7 | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | Q/R/Q/Q | ERROR |

C=COMPLETE, R=RUNNING, Q=QUEUED. Orden cpu/cpu2/gpu/tpu. Saldo = total − used − reserved.

## Diff vs DF1 (baseline: W21C+7Q, X11R+17Q+0C, Y cpu/cpu2/tpu RUNNING gpu QUEUED, kmap 7ERROR, cuota GPU 0s/21600s TPU 0s/72000s en 8, refresh 2026-12-19, wav840)
- Kernels: **3 cambios, todos RUNNING→COMPLETE** (`DIFF_VS_DF1 [["descargaintelectual","voicebox-x-cpu","RUNNING","COMPLETE"],["fernandocarrerar","voicebox-y-cpu2","RUNNING","COMPLETE"],["fernandocarrerar","voicebox-y-tpu","RUNNING","COMPLETE"]]`). W y kmap idénticos a DF1. **X COMPLETE vigentes: 1; Y COMPLETE vigentes: 2.**
- Cuota: **sin cambios** en las 8 cuentas (GPU 0s/21600s saldo 21600s, TPU 0s/72000s saldo 72000s, reserved 0, refresh 2026-12-19; `DIFF_CUOTA_VS_DF1 []`).
- wav diff vs DF1: 0 (840).

## Ejecución / evidencia
- Script: `dg1-censo.py` adaptado de `df1-censo.py` (renombres df1→dg1, DF1→DG1, de1→df1, DE1→DF1 con placeholders; baseline corregida a DF1 00:15-00:23 MST Dec16, X11R+17Q+0C; salida `dg1-censo.json`, `DG1_RESUME`, diff vs `df1-censo.json`); `py_compile` OK. Credenciales solo por ruta: `~/.kaggle/testing-accounts.json` (idx0-6) y `~/.kaggle/kaggle.json` (principal fernandocarrerar); valores nunca impresos, errores saneados.
- Corrida con `~/.venv-kaggle/bin/python`: ts_utc 2026-12-16T07:49:01Z (00:49 MST), RONDA 1 targets=75, fin 00:57 MST, **rc=0**, restantes_exc 0 (`dg1-censo.log`, `dg1-censo.json`). Sin push/cancel/descarga en este censo; cero cómputo locales; nada en /tmp; sin push a Kaggle ni GitHub.
- kmap solo lectura, nunca tocado/cancelado.
- Relevo DG2: **descargar/verificar los 3 COMPLETE nuevos** — X `descargaintelectual/voicebox-x-cpu`, Y `fernandocarrerar/voicebox-y-cpu2` y `fernandocarrerar/voicebox-y-tpu` (anti-duplicado); vigilar próximos COMPLETE entre los 10 X RUNNING y Y y-cpu RUNNING.
