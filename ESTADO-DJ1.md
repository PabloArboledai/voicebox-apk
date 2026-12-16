# DJ1 censo VOICEBOX SOLO KAGGLE — 02:59-03:07 MST Dec 16

## Resumen
- **75/75 targets ok, restantes_exc 0, quota_ok 8/8, rc=0, duración 493,3 s.** Solo lectura Kaggle: W28+X28 en 7 cuentas testing + Y4 en fernandocarrerar + kmap7 solo lectura + cuota GPU/TPU en 8 cuentas (=75).
- **W 21 COMPLETE + 7 QUEUED** (sin cambio vs DI/DI1). Patrón por cuenta: w-cpu COMPLETE, w-cpu2 COMPLETE, w-gpu QUEUED, w-tpu COMPLETE.
- **X 3 RUNNING + 24 QUEUED + 1 COMPLETE** (DI/DI1: 4R+23Q+1C). **1 X COMPLETE nuevo:** `desintel/voicebox-x-cpu2` (RUNNING→COMPLETE). Además 1 retroceso a QUEUED: `pabloalboreda/voicebox-x-cpu2` COMPLETE→QUEUED (ese COMPLETE ya constaba con marker del vigilante en DI/DI2; causa del retroceso no determinada por el censo). X RUNNING restantes: `desintel/voicebox-x-tpu`, `felipeoctavi0/voicebox-x-cpu`, `pabloalboreda/voicebox-x-cpu`.
- **Y fernandocarrerar: 3 COMPLETE + 1 QUEUED** — y-cpu COMPLETE, y-cpu2 COMPLETE, y-gpu QUEUED, y-tpu COMPLETE (sin cambio vs DI/DI1; solo queda gpu QUEUED).
- **kmap** `kmap-gateway-qwen2-5-0-5b`: **7 ERROR**, solo lectura status, intacto, nunca tocado/cancelado (sin cambio vs DI/DI1).
- **Cuota quemada en 8/8:** GPU used 0s / total 21600s (saldo 21600s = 6 h), TPU used 0s / total 72000s (saldo 72000s = 20 h), reserved 0s/0s, refresh 2026-12-19T00:00:00.000Z (sin cambio vs DI/DI1).
- wav continuo-kaggle: 894 (sin cambio vs baseline DI 894 RIFF894; conteo local de referencia del script, cero cómputo en locales de Rubén).
- **Novedad real vs DI/DI1: SÍ en Kaggle — 1 COMPLETE nuevo por descargar/verificar:** X `desintel/voicebox-x-cpu2`; y 1 retroceso `pabloalboreda/voicebox-x-cpu2` COMPLETE→QUEUED ya con marker. W, Y, kmap, cuota y wav idénticos a DI/DI1.

## Tabla cuenta / cuota quemada / uso / saldo
| Cuenta | GPU quemada/reserved/total (saldo) | TPU quemada/reserved/total (saldo) | Refresh | W (cpu/cpu2/gpu/tpu) | X (cpu/cpu2/gpu/tpu) / Y | kmap |
|---|---|---|---|---|---|---|
| fernandocarrerar | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | — | Y: COMPLETE/COMPLETE/QUEUED/COMPLETE | — |
| desintel | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | Q/C/Q/R | ERROR |
| descargaintelectual | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | Q/Q/Q/Q | ERROR |
| felipeoctavi0 | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | R/Q/Q/Q | ERROR |
| eduardolicatero | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | Q/Q/Q/Q | ERROR |
| miguelmartinez119 | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | Q/Q/Q/Q | ERROR |
| pabloalboreda | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | R/Q/Q/Q | ERROR |
| descargaintelectual7 | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | Q/Q/Q/Q | ERROR |

C=COMPLETE, R=RUNNING, Q=QUEUED. Orden cpu/cpu2/gpu/tpu. Saldo = total − used − reserved. Uso/quemada = used.

## Diff vs DI1 / baseline DI (DI cierre 02:54 MST Dec 16: wav894 RIFF894, X4R+23Q+1C, Y fernandocarrerar 3C+gpu QUEUED, W21C+7Q, kmap 7ERROR solo lectura intacto nunca tocar/cancelar, cuota GPU/TPU quemada 0s/0s en 8/8 cuentas fernandocarrerar, desintel, descargaintelectual, felipeoctavi0, eduardolicatero, miguelmartinez119, pabloalboreda, descargaintelectual7, refresh 2026-12-19)
- Kernels: **2 cambios vs `di1-censo.json`**, ambos en x-cpu2 (`DIFF_VS_DI1 [["desintel","voicebox-x-cpu2","RUNNING","COMPLETE"],["pabloalboreda","voicebox-x-cpu2","COMPLETE","QUEUED"]]`). W, Y y kmap idénticos. **X COMPLETE vigentes: 1 (`desintel/voicebox-x-cpu2`); Y COMPLETE vigentes: 3.**
- Cuota: **sin cambios** en las 8 cuentas (GPU 0s/21600s saldo 21600s, TPU 0s/72000s saldo 72000s, reserved 0, refresh 2026-12-19; `DIFF_CUOTA_VS_DI1 []`).
- wav: 894, diff vs baseline DI 0; `WAV_DIFF_VS_DI1 0`.

## Ejecución / evidencia
- Leídos `ESTADO-DI.md`, `ESTADO-DI1.md`, `ESTADO-DI2.md` antes de actuar.
- Script: `dj1-censo.py` adaptado de `di1-censo.py` (renombres di1→dj1, DI1→DJ1 con placeholders para el previo, diff vs `di1-censo.json`, salida `dj1-censo.json`, `DJ1_RESUME`; baseline corregida a DI cierre 02:54 MST Dec 16, wav894 RIFF894, X4R+23Q+1C, Y 3C+gpu QUEUED, W21C+7Q, kmap7ERROR, cuota 0s/0s 8/8 refresh 2026-12-19); `py_compile` OK.
- Credenciales solo por ruta: `~/.kaggle/testing-accounts.json` (idx0-6) y `~/.kaggle/kaggle.json` (principal fernandocarrerar); valores nunca impresos, errores saneados.
- Corrida con `~/.venv-kaggle/bin/python`: inicio 02:59:03 MST Dec 16, ts_utc 2026-12-16T09:59:03Z, RONDA 1 targets=75, RONDA 2 targets=0, fin 03:07:17 MST, **rc=0**, restantes_exc 0, duración 493,3 s (`dj1-censo.log`, `dj1-censo.json`). Sin push/cancel/descarga en este censo; cero cómputo en locales de Rubén, solo Kaggle; nada en /tmp; sin push a Kaggle ni GitHub.
- kmap solo lectura, intacto, nunca tocado/cancelado. Vigilante/repush no duplicados ni parados (no tocados por este censo).
- Relevo DJ2: **descargar/verificar el COMPLETE nuevo** X `desintel/voicebox-x-cpu2` (anti-duplicado, timeout 3600/page-size 200 como en DI2); vigilar los 3 X RUNNING restantes y el retroceso `pabloalboreda/voicebox-x-cpu2` a QUEUED.
