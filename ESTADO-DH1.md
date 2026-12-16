# DH1 censo VOICEBOX SOLO KAGGLE — 01:45-01:58 MST Dec 16

## Resumen
- **75/75 targets ok, restantes_exc 0, quota_ok 8/8, rc=0, duración 815,9 s.** Solo lectura Kaggle: W28+X28 en 7 cuentas testing + Y4 en fernandocarrerar + kmap7 solo lectura + cuota GPU/TPU en 8 cuentas (=75).
- **W 21 COMPLETE + 7 QUEUED** (sin cambio vs DG). Patrón por cuenta: w-cpu COMPLETE, w-cpu2 COMPLETE, w-gpu QUEUED, w-tpu COMPLETE.
- **X 7 RUNNING + 19 QUEUED + 2 COMPLETE** (DG: 10R+17Q+1C). **2 X COMPLETE nuevos:** `felipeoctavi0/voicebox-x-cpu2` y `eduardolicatero/voicebox-x-cpu2` (RUNNING→COMPLETE). Además `descargaintelectual/voicebox-x-cpu` COMPLETE→QUEUED (ya descargado en DG, nueva corrida en cola) y `descargaintelectual7/voicebox-x-cpu2` RUNNING→QUEUED (observado, causa no determinada por el censo; en DG constaba como espera 1).
- **Y fernandocarrerar: 3 COMPLETE + 1 QUEUED** — y-cpu COMPLETE (**nuevo**, RUNNING→COMPLETE), y-cpu2 COMPLETE, y-gpu QUEUED, y-tpu COMPLETE (DG: cpu RUNNING, cpu2/tpu COMPLETE ya descargados, gpu QUEUED).
- **kmap** `kmap-gateway-qwen2-5-0-5b`: **7 ERROR**, solo lectura status, nunca tocado/cancelado (sin cambio vs DG).
- **Cuota quemada en 8/8:** GPU used 0s / total 21600s (saldo 21600s = 6 h), TPU used 0s / total 72000s (saldo 72000s = 20 h), reserved 0s/0s, refresh 2026-12-19T00:00:00.000Z (sin cambio vs DG).
- wav continuo-kaggle: 876 (sin cambio vs baseline DG 876; diff vs `dg1-censo.json` +36 = los 36 wav que DG2 ya descargó de y-cpu2/y-tpu, no novedad DH1; conteo local de referencia del script, cero cómputo locales Rubén).
- **Novedad real vs DG: 3 COMPLETE nuevos por descargar** — 2 X (`felipeoctavi0/voicebox-x-cpu2`, `eduardolicatero/voicebox-x-cpu2`) + 1 Y (`fernandocarrerar/voicebox-y-cpu`); y 2 retrocesos a QUEUED (`descargaintelectual/voicebox-x-cpu` C→Q, `descargaintelectual7/voicebox-x-cpu2` R→Q). W, kmap, cuota y wav idénticos a DG.

## Tabla cuenta / cuota quemada / saldo
| Cuenta | GPU quemada/reserved/total (saldo) | TPU quemada/reserved/total (saldo) | Refresh | W (cpu/cpu2/gpu/tpu) | X (cpu/cpu2/gpu/tpu) / Y | kmap |
|---|---|---|---|---|---|---|
| fernandocarrerar | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | — | Y: COMPLETE/COMPLETE/QUEUED/COMPLETE | — |
| desintel | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | Q/R/Q/R | ERROR |
| descargaintelectual | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | Q/R/Q/Q | ERROR |
| felipeoctavi0 | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | R/C/Q/Q | ERROR |
| eduardolicatero | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | Q/C/Q/Q | ERROR |
| miguelmartinez119 | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | Q/R/Q/Q | ERROR |
| pabloalboreda | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | R/R/Q/Q | ERROR |
| descargaintelectual7 | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | Q/Q/Q/Q | ERROR |

C=COMPLETE, R=RUNNING, Q=QUEUED. Orden cpu/cpu2/gpu/tpu. Saldo = total − used − reserved.

## Diff vs DG1 / baseline DG (DG: wav876, W21C+7Q, X10R+17Q+1C, Y cpu RUNNING cpu2/tpu COMPLETE gpu QUEUED, kmap 7ERROR, cuota GPU 0s/21600s TPU 0s/72000s en 8, refresh 2026-12-19)
- Kernels: **5 cambios vs `dg1-censo.json`** (`DIFF_VS_DG1 [["descargaintelectual","voicebox-x-cpu","COMPLETE","QUEUED"],["felipeoctavi0","voicebox-x-cpu2","RUNNING","COMPLETE"],["eduardolicatero","voicebox-x-cpu2","RUNNING","COMPLETE"],["descargaintelectual7","voicebox-x-cpu2","RUNNING","QUEUED"],["fernandocarrerar","voicebox-y-cpu","RUNNING","COMPLETE"]]`). W y kmap idénticos. **X COMPLETE vigentes: 2; Y COMPLETE vigentes: 3.**
- Cuota: **sin cambios** en las 8 cuentas (GPU 0s/21600s saldo 21600s, TPU 0s/72000s saldo 72000s, reserved 0, refresh 2026-12-19; `DIFF_CUOTA_VS_DG1 []`).
- wav: 876, diff vs baseline DG 0; `WAV_DIFF_VS_DG1 36` refleja solo la descarga DG2 ya conocida (840→876).

## Ejecución / evidencia
- Script: `dh1-censo.py` adaptado de `dg1-censo.py` (renombres dg1→dh1, DG1→DH1, df1→dg1, DF1→DG1 con placeholders; baseline corregida a DG cierre 01:38 MST Dec16, wav876, X10R+17Q+1C; salida `dh1-censo.json`, `DH1_RESUME`, diff vs `dg1-censo.json`); `py_compile` OK. Credenciales solo por ruta: `~/.kaggle/testing-accounts.json` (idx0-6) y `~/.kaggle/kaggle.json` (principal fernandocarrerar); valores nunca impresos, errores saneados.
- Corrida con `~/.venv-kaggle/bin/python`: ts_utc 2026-12-16T08:45:05Z (01:45 MST), RONDA 1 targets=75, fin 01:58 MST, **rc=0**, restantes_exc 0 (`dh1-censo.log`, `dh1-censo.json`). Sin push/cancel/descarga en este censo; cero cómputo locales; nada en /tmp; sin push a Kaggle ni GitHub.
- kmap solo lectura, nunca tocado/cancelado. Vigilante pid2121 y repush pid2572 únicos vivos, no duplicados ni parados.
- Relevo DH2: **descargar/verificar los 3 COMPLETE nuevos** — X `felipeoctavi0/voicebox-x-cpu2`, X `eduardolicatero/voicebox-x-cpu2`, Y `fernandocarrerar/voicebox-y-cpu` (anti-duplicado, timeout 3600/page-size 200 como en DG2); vigilar los 7 X RUNNING restantes y los 2 QUEUED que retrocedieron.
