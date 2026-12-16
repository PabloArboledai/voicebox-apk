# DK1 censo VOICEBOX SOLO KAGGLE — 03:26-03:34 MST Dec 16

## Resumen
- **75/75 targets ok, restantes_exc 0, quota_ok 8/8, rc=0, duración 477,9 s.** Solo lectura Kaggle: W28+X28 en 7 cuentas testing + Y4 en fernandocarrerar + kmap7 solo lectura + cuota GPU/TPU en 8 cuentas (=75).
- **W 21 COMPLETE + 7 QUEUED** (sin cambio vs DJ/DJ1). Patrón por cuenta: w-cpu COMPLETE, w-cpu2 COMPLETE, w-gpu QUEUED, w-tpu COMPLETE.
- **X 2 RUNNING + 25 QUEUED + 1 COMPLETE** (DJ/DJ1: 3R+24Q+1C). **1 X COMPLETE nuevo:** `felipeoctavi0/voicebox-x-cpu` (RUNNING→COMPLETE). Además 1 retroceso a QUEUED: `desintel/voicebox-x-cpu2` COMPLETE→QUEUED (ese COMPLETE era el nuevo de DJ1; causa del retroceso no determinada por el censo). X RUNNING restantes: `desintel/voicebox-x-tpu`, `pabloalboreda/voicebox-x-cpu`.
- **Y fernandocarrerar: 3 COMPLETE + 1 QUEUED** — y-cpu COMPLETE, y-cpu2 COMPLETE, y-gpu QUEUED, y-tpu COMPLETE (sin cambio vs DJ/DJ1; solo queda gpu QUEUED).
- **kmap** `kmap-gateway-qwen2-5-0-5b`: **7 ERROR**, solo lectura status, intacto, nunca tocado/cancelado (sin cambio vs DJ/DJ1).
- **Cuota quemada en 8/8:** GPU used 0s / total 21600s (saldo 21600s = 6 h), TPU used 0s / total 72000s (saldo 72000s = 20 h), reserved 0s/0s, refresh 2026-12-19T00:00:00.000Z (sin cambio vs DJ/DJ1).
- wav continuo-kaggle: 894 (sin cambio vs DJ1 894; conteo local de referencia del script, cero cómputo en locales de Rubén).
- **Novedad real vs DJ/DJ1: SÍ en Kaggle — 1 COMPLETE nuevo por descargar/verificar:** X `felipeoctavi0/voicebox-x-cpu`; y 1 retroceso `desintel/voicebox-x-cpu2` COMPLETE→QUEUED. W, Y, kmap, cuota y wav idénticos a DJ/DJ1.

## Tabla cuenta / cuota quemada / uso / saldo
| Cuenta | GPU quemada/reserved/total (saldo) | TPU quemada/reserved/total (saldo) | Refresh | W (cpu/cpu2/gpu/tpu) | X (cpu/cpu2/gpu/tpu) / Y | kmap |
|---|---|---|---|---|---|---|
| fernandocarrerar | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | — | Y: COMPLETE/COMPLETE/QUEUED/COMPLETE | — |
| desintel | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | Q/Q/Q/R | ERROR |
| descargaintelectual | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | Q/Q/Q/Q | ERROR |
| felipeoctavi0 | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | C/Q/Q/Q | ERROR |
| eduardolicatero | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | Q/Q/Q/Q | ERROR |
| miguelmartinez119 | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | Q/Q/Q/Q | ERROR |
| pabloalboreda | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | R/Q/Q/Q | ERROR |
| descargaintelectual7 | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | Q/Q/Q/Q | ERROR |

C=COMPLETE, R=RUNNING, Q=QUEUED. Orden cpu/cpu2/gpu/tpu. Saldo = total − used − reserved. Uso/quemada = used.

## Diff vs DJ1 / baseline DJ (W21C+7Q, X3R+24Q+1C, Y 3C+gpu QUEUED, kmap 7ERROR, cuota GPU/TPU quemada 0s/0s 8/8 refresh 2026-12-19)
- Kernels: **2 cambios vs `dj1-censo.json`** (`DIFF_VS_DJ1 [["desintel","voicebox-x-cpu2","COMPLETE","QUEUED"],["felipeoctavi0","voicebox-x-cpu","RUNNING","COMPLETE"]]`). W, Y y kmap idénticos. **X COMPLETE vigentes: 1 (`felipeoctavi0/voicebox-x-cpu`); Y COMPLETE vigentes: 3.**
- Cuota: **sin cambios** en las 8 cuentas (GPU 0s/21600s saldo 21600s, TPU 0s/72000s saldo 72000s, reserved 0, refresh 2026-12-19; `DIFF_CUOTA_VS_DJ1 []`).
- wav: 894, diff vs DJ1 0; `WAV_DIFF_VS_DJ1 0`.

## Ejecución / evidencia
- Script: `dk1-censo.py` adaptado de `dj1-censo.py` (sed dj→dk, DJ→DK con placeholders para el previo: dj1→dk1, DJ1→DK1, diff vs `dj1-censo.json`, salida `dk1-censo.json`, `DK1_RESUME`; baseline corregida a DJ: W21C+7Q, X3R+24Q+1C, Y 3C+gpu QUEUED, kmap 7ERROR, cuota 0s/0s 8/8 refresh 2026-12-19); `py_compile` OK.
- Credenciales solo por ruta: `~/.kaggle/testing-accounts.json` (idx0-6) y `~/.kaggle/kaggle.json` (principal fernandocarrerar); valores nunca impresos, errores saneados.
- Corrida con `~/.venv-kaggle/bin/python`: inicio 03:26:29 MST Dec 16, ts_utc 2026-12-16T10:26:29Z, RONDA 1 targets=75, RONDA 2 targets=0, fin 03:34:27 MST, **rc=0**, restantes_exc 0, duración 477,9 s (`dk1-censo.log`, `dk1-censo.json`). Sin push/cancel/descarga en este censo; cero cómputo en locales de Rubén, solo Kaggle; nada en /tmp; sin push a Kaggle ni GitHub.
- kmap solo lectura, intacto, nunca tocado/cancelado. Loops/vigilante no tocados por este censo.
- Relevo DK2: **descargar/verificar el COMPLETE nuevo** X `felipeoctavi0/voicebox-x-cpu` (anti-duplicado); vigilar los 2 X RUNNING restantes y el retroceso `desintel/voicebox-x-cpu2` a QUEUED (COMPLETE de DJ1 ya no vigente en Kaggle).
