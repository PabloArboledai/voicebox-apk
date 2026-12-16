# DI1 censo VOICEBOX SOLO KAGGLE — 02:30-02:36 MST Dec 16

## Resumen
- **75/75 targets ok, restantes_exc 0, quota_ok 8/8, rc=0, duración 345,4 s.** Solo lectura Kaggle: W28+X28 en 7 cuentas testing + Y4 en fernandocarrerar + kmap7 solo lectura + cuota GPU/TPU en 8 cuentas (=75).
- **W 21 COMPLETE + 7 QUEUED** (sin cambio vs DH). Patrón por cuenta: w-cpu COMPLETE, w-cpu2 COMPLETE, w-gpu QUEUED, w-tpu COMPLETE.
- **X 4 RUNNING + 23 QUEUED + 1 COMPLETE** (DH: 7R+19Q+2C). **1 X COMPLETE nuevo:** `pabloalboreda/voicebox-x-cpu2` (RUNNING→COMPLETE). Además 4 retrocesos a QUEUED, todos en x-cpu2: `descargaintelectual` RUNNING→QUEUED, `miguelmartinez119` RUNNING→QUEUED, `felipeoctavi0` COMPLETE→QUEUED y `eduardolicatero` COMPLETE→QUEUED (estos 2 COMPLETE ya constaban descargados/verificados anti-duplicado en DH2; causa de los retrocesos no determinada por el censo).
- **Y fernandocarrerar: 3 COMPLETE + 1 QUEUED** — y-cpu COMPLETE, y-cpu2 COMPLETE, y-gpu QUEUED, y-tpu COMPLETE (sin cambio vs DH).
- **kmap** `kmap-gateway-qwen2-5-0-5b`: **7 ERROR**, solo lectura status, nunca tocado/cancelado (sin cambio vs DH).
- **Cuota quemada en 8/8:** GPU used 0s / total 21600s (saldo 21600s = 6 h), TPU used 0s / total 72000s (saldo 72000s = 20 h), reserved 0s/0s, refresh 2026-12-19T00:00:00.000Z (sin cambio vs DH).
- wav continuo-kaggle: 894 (sin cambio vs baseline DH 894; diff vs `dh1-censo.json` +18 = los 18 wav que DH2 ya descargó de y-cpu, no novedad DI1; conteo local de referencia del script, cero cómputo locales Rubén).
- **Novedad real vs DH: 1 COMPLETE nuevo por descargar** — X `pabloalboreda/voicebox-x-cpu2`; y 4 retrocesos x-cpu2 a QUEUED (2 RUNNING→QUEUED, 2 COMPLETE→QUEUED ya descargados). X RUNNING restantes: `desintel/voicebox-x-cpu2`, `desintel/voicebox-x-tpu`, `felipeoctavi0/voicebox-x-cpu`, `pabloalboreda/voicebox-x-cpu`. W, Y, kmap, cuota y wav idénticos a DH.

## Tabla cuenta / cuota quemada / saldo
| Cuenta | GPU quemada/reserved/total (saldo) | TPU quemada/reserved/total (saldo) | Refresh | W (cpu/cpu2/gpu/tpu) | X (cpu/cpu2/gpu/tpu) / Y | kmap |
|---|---|---|---|---|---|---|
| fernandocarrerar | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | — | Y: COMPLETE/COMPLETE/QUEUED/COMPLETE | — |
| desintel | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | Q/R/Q/R | ERROR |
| descargaintelectual | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | Q/Q/Q/Q | ERROR |
| felipeoctavi0 | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | R/Q/Q/Q | ERROR |
| eduardolicatero | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | Q/Q/Q/Q | ERROR |
| miguelmartinez119 | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | Q/Q/Q/Q | ERROR |
| pabloalboreda | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | R/C/Q/Q | ERROR |
| descargaintelectual7 | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | Q/Q/Q/Q | ERROR |

C=COMPLETE, R=RUNNING, Q=QUEUED. Orden cpu/cpu2/gpu/tpu. Saldo = total − used − reserved.

## Diff vs DH1 / baseline DH (DH: wav894, W21C+7Q, X7R+19Q+2C, Y fernandocarrerar 3C+1Q gpu QUEUED, kmap 7ERROR, cuota GPU 0s/21600s TPU 0s/72000s en 8, refresh 2026-12-19)
- Kernels: **5 cambios vs `dh1-censo.json`**, todos en x-cpu2 (`DIFF_VS_DH1 [["descargaintelectual","voicebox-x-cpu2","RUNNING","QUEUED"],["felipeoctavi0","voicebox-x-cpu2","COMPLETE","QUEUED"],["eduardolicatero","voicebox-x-cpu2","COMPLETE","QUEUED"],["miguelmartinez119","voicebox-x-cpu2","RUNNING","QUEUED"],["pabloalboreda","voicebox-x-cpu2","RUNNING","COMPLETE"]]`). W, Y y kmap idénticos. **X COMPLETE vigentes: 1; Y COMPLETE vigentes: 3.**
- Cuota: **sin cambios** en las 8 cuentas (GPU 0s/21600s saldo 21600s, TPU 0s/72000s saldo 72000s, reserved 0, refresh 2026-12-19; `DIFF_CUOTA_VS_DH1 []`).
- wav: 894, diff vs baseline DH 0; `WAV_DIFF_VS_DH1 18` refleja solo la descarga DH2 ya conocida (876→894).

## Ejecución / evidencia
- Script: `di1-censo.py` adaptado de `dh1-censo.py` (renombres dh1→di1, DH1→DI1, dg1→dh1, DG1→DH1 con placeholders; baseline corregida a DH cierre 02:24 MST Dec16, wav894, X7R+19Q+2C, Y 3C+1Q; salida `di1-censo.json`, `DI1_RESUME`, diff vs `dh1-censo.json`); `py_compile` OK. Credenciales solo por ruta: `~/.kaggle/testing-accounts.json` (idx0-6) y `~/.kaggle/kaggle.json` (principal fernandocarrerar); valores nunca impresos, errores saneados.
- Corrida con `~/.venv-kaggle/bin/python`: inicio 02:30:57 MST, ts_utc 2026-12-16T09:30:58Z, RONDA 1 targets=75, RONDA 2 targets=0, fin 02:36:43 MST, **rc=0**, restantes_exc 0 (`di1-censo.log`, `di1-censo.json`). Sin push/cancel/descarga en este censo; cero cómputo locales; nada en /tmp; sin push a Kaggle ni GitHub.
- kmap solo lectura, nunca tocado/cancelado. Vigilante/repush no duplicados ni parados (no tocados por este censo).
- Relevo DI2: **descargar/verificar el COMPLETE nuevo** X `pabloalboreda/voicebox-x-cpu2` (anti-duplicado, timeout 3600/page-size 200 como en DH2); vigilar los 4 X RUNNING restantes y los 4 x-cpu2 que retrocedieron a QUEUED.
