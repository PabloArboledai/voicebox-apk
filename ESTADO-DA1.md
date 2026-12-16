# DA1 censo VOICEBOX SOLO KAGGLE — 22:09-22:14 MST Dec 15

## Resumen
- **75/75 targets ok, restantes_exc 0, quota_ok 8/8, rc=0.** Solo lectura Kaggle: W28+X28 en 7 cuentas testing + Y4 en fernandocarrerar + kmap7 solo lectura + cuota GPU/TPU en 8 cuentas (=75).
- **W 21 COMPLETE + 7 QUEUED** (sin cambio vs CZ1). Patrón por cuenta: w-cpu COMPLETE, w-cpu2 COMPLETE, w-gpu QUEUED, w-tpu COMPLETE.
- **X 13 RUNNING + 15 QUEUED + 0 COMPLETE** (CZ1: 13R+13Q+2C). **0 COMPLETE nuevos. Los 2 COMPLETE de CZ1 relanzados a QUEUED** (oleada vía repush existente): `felipeoctavi0/voicebox-x-tpu` y `eduardolicatero/voicebox-x-tpu`.
- **Y fernandocarrerar:** y-cpu RUNNING, y-cpu2 RUNNING, y-gpu QUEUED, y-tpu RUNNING (sin cambio vs CZ1).
- **kmap** `kmap-gateway-qwen2-5-0-5b`: **7 ERROR**, solo lectura status, nunca tocado/cancelado (sin cambio vs CZ1).
- **Cuota quemada en 8/8:** GPU used 0s / total 21600s (saldo 21600s = 6 h), TPU used 0s / total 72000s (saldo 72000s = 20 h), reserved 0s/0s, refresh 2026-12-19T00:00:00.000Z (sin cambio vs CZ1).
- wav continuo-kaggle: 840 (diff vs CZ1 0; conteo local de referencia del script, cero cómputo locales Rubén).

## Tabla cuenta / cuota quemada / saldo
| Cuenta | GPU quemada/reserved/total (saldo) | TPU quemada/reserved/total (saldo) | Refresh | W (cpu/cpu2/gpu/tpu) | X (cpu/cpu2/gpu/tpu) / Y | kmap |
|---|---|---|---|---|---|---|
| fernandocarrerar | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | — | Y: RUNNING/RUNNING/QUEUED/RUNNING | — |
| desintel | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | Q/R/Q/Q | ERROR |
| descargaintelectual | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | R/R/Q/R | ERROR |
| felipeoctavi0 | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | R/R/Q/**Q** | ERROR |
| eduardolicatero | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | Q/R/Q/**Q** | ERROR |
| miguelmartinez119 | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | R/R/Q/R | ERROR |
| pabloalboreda | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | Q/R/Q/Q | ERROR |
| descargaintelectual7 | 0s/0s/21600s (21600s) | 0s/0s/72000s (72000s) | 2026-12-19 | C/C/Q/C | Q/R/Q/R | ERROR |

C=COMPLETE, R=RUNNING, Q=QUEUED. Orden cpu/cpu2/gpu/tpu. Saldo = total − used − reserved.

## Diff vs CZ1 (baseline: W21C+7Q, X13R+13Q+2C, Y cpu/cpu2/tpu RUNNING gpu QUEUED, kmap 7ERROR, cuota 0s/0s en 8)
- Kernels reales: **solo 2 cambios**, ambos X: `felipeoctavi0/voicebox-x-tpu` COMPLETE→QUEUED, `eduardolicatero/voicebox-x-tpu` COMPLETE→QUEUED. W sin cambios, kmap sin cambios, Y sin cambios. **X COMPLETE vigentes: 0** (ningún COMPLETE nuevo descargable en X/Y en este censo).
- Cuota: **sin cambios** en las 8 cuentas (GPU 0s/21600s saldo 21600s, TPU 0s/72000s saldo 72000s, reserved 0, refresh 2026-12-19; `DIFF_CUOTA_VS_CZ1 []`).
- wav diff vs CZ1: 0 (840).

## Ejecución / evidencia
- Script: `da1-censo.py` adaptado de `cz1-censo.py` (baseline CZ, salida `da1-censo.json`, `DA1_RESUME`, diff vs `cz1-censo.json`; diff del script solo renombres CZ1→DA1/CY1→CZ1 + baseline). Credenciales solo por ruta: `~/.kaggle/testing-accounts.json` (idx0-6) y `~/.kaggle/kaggle.json` (principal); valores nunca impresos, errores saneados.
- Corrida con `~/.venv-kaggle/bin/python`: inicio ts_utc 2026-12-16T05:09:00Z (22:09 MST), RONDA 1 targets=75. La primera pasada fue cortada por timeout de dispatch de la herramienta (180 s) con 58/75 guardados en JSON incremental; reanudada con `DA1_RESUME=1` 22:13:42 MST (targets=17 restantes, reutiliza ok), fin 22:14:29 MST, duración resume 44.3 s, **rc=0**, restantes_exc 0 (`da1-censo.log`, `da1-censo.json`). Sin push/cancel/descarga en este censo; cero locales; nada en /tmp.
- Vigilante pid316934 / repush pid316935 únicos vivos verificados antes (22:08 MST, elapsed 01:09:06) y después (22:14 MST, elapsed 01:15:51), no duplicados, nada parado. kmap solo lectura, nunca tocado/cancelado.
- Relevo DA2: 0 COMPLETE X/Y nuevos en este censo; los 2 x-tpu COMPLETE de CZ1 ya están relanzados a QUEUED.
