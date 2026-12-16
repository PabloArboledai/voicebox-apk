# CZ1 censo VOICEBOX SOLO KAGGLE — 21:40-21:47 MST Dec 15

## Resumen
- **75/75 targets ok, restantes_exc 0, quota_ok 8/8, rc=0, duración 394.0 s.** Solo lectura Kaggle: W28+X28 en 7 cuentas testing + Y4 en fernandocarrerar + kmap7 solo lectura + cuota GPU/TPU en 8 cuentas.
- **W 21 COMPLETE + 7 QUEUED** (sin cambio vs CY1). Patrón por cuenta: w-cpu COMPLETE, w-cpu2 COMPLETE, w-gpu QUEUED, w-tpu COMPLETE.
- **X 13 RUNNING + 13 QUEUED + 2 COMPLETE** (CY1: 14R+11Q+3C). **1 COMPLETE nuevo:** `eduardolicatero/voicebox-x-tpu` (RUNNING en CY1). **2 COMPLETE previos relanzados a QUEUED** (oleada vía repush existente): `desintel/voicebox-x-cpu` y `eduardolicatero/voicebox-x-cpu`. COMPLETE X vigentes: felipeoctavi0 x-tpu, eduardolicatero x-tpu.
- **Y fernandocarrerar:** y-cpu RUNNING, y-cpu2 RUNNING, y-gpu QUEUED, y-tpu RUNNING (sin cambio vs CY1).
- **kmap** `kmap-gateway-qwen2-5-0-5b`: **7 ERROR**, solo lectura status, nunca tocado/cancelado (sin cambio vs CY1).
- **Cuota quemada en 8/8:** GPU used 0s / total 21600s, TPU used 0s / total 72000s, reserved 0s/0s, refresh 2026-12-19T00:00:00.000Z (sin cambio vs CY1).
- wav continuo-kaggle: 840 (diff vs CY1 0; conteo local de referencia del script, cero cómputo locales Rubén).

## Tabla cuenta / cuota / uso
| Cuenta | GPU used/reserved/total | TPU used/reserved/total | Refresh | W (cpu/cpu2/gpu/tpu) | X (cpu/cpu2/gpu/tpu) / Y | kmap |
|---|---|---|---|---|---|---|
| fernandocarrerar | 0s/0s/21600s | 0s/0s/72000s | 2026-12-19 | — | Y: RUNNING/RUNNING/QUEUED/RUNNING | — |
| desintel | 0s/0s/21600s | 0s/0s/72000s | 2026-12-19 | C/C/Q/C | **Q**/R/Q/Q | ERROR |
| descargaintelectual | 0s/0s/21600s | 0s/0s/72000s | 2026-12-19 | C/C/Q/C | R/R/Q/R | ERROR |
| felipeoctavi0 | 0s/0s/21600s | 0s/0s/72000s | 2026-12-19 | C/C/Q/C | R/R/Q/C | ERROR |
| eduardolicatero | 0s/0s/21600s | 0s/0s/72000s | 2026-12-19 | C/C/Q/C | **Q**/R/Q/**C** | ERROR |
| miguelmartinez119 | 0s/0s/21600s | 0s/0s/72000s | 2026-12-19 | C/C/Q/C | R/R/Q/R | ERROR |
| pabloalboreda | 0s/0s/21600s | 0s/0s/72000s | 2026-12-19 | C/C/Q/C | Q/R/Q/Q | ERROR |
| descargaintelectual7 | 0s/0s/21600s | 0s/0s/72000s | 2026-12-19 | C/C/Q/C | Q/R/Q/R | ERROR |

C=COMPLETE, R=RUNNING, Q=QUEUED. Orden cpu/cpu2/gpu/tpu.

## Diff vs CY1 (baseline: W21C+7Q, X14R+11Q+3C, Y cpu/cpu2/tpu RUNNING gpu QUEUED, kmap 7ERROR, cuota 0s/0s en 8)
- Kernels reales: **solo 3 cambios**, todos X: `desintel/voicebox-x-cpu` COMPLETE→QUEUED, `eduardolicatero/voicebox-x-cpu` COMPLETE→QUEUED, `eduardolicatero/voicebox-x-tpu` RUNNING→COMPLETE. W sin cambios, kmap sin cambios, Y sin cambios.
- Cuota: **sin cambios** en las 8 cuentas (GPU 0s/21600s, TPU 0s/72000s, reserved 0, refresh 2026-12-19; `DIFF_CUOTA_VS_CY1 []`).
- wav diff vs CY1: 0 (840).

## Ejecución / evidencia
- Script: `cz1-censo.py` adaptado de `cy1-censo.py` (baseline CY, salida `cz1-censo.json`, `CZ1_RESUME`, diff vs `cy1-censo.json`). Credenciales solo por ruta: `~/.kaggle/testing-accounts.json` (idx0-6) y `~/.kaggle/kaggle.json` (principal); valores nunca impresos, errores saneados.
- Corrida única con `~/.venv-kaggle/bin/python` 21:40:30-21:47:04 MST aprox. (ts_utc 2026-12-16T04:40:30Z, 394.0 s), rc=0, restantes_exc 0 (`cz1-censo.log`, `cz1-censo.json`). Sin push/cancel/descarga en este censo; cero locales; nada en /tmp.
- Vigilante pid316934 / repush pid316935 únicos vivos verificados antes (21:40 MST, elapsed 41:18) y después (21:47 MST, elapsed 48:29), no duplicados, nada parado. kmap solo lectura, nunca tocado/cancelado.
- Relevo CZ2: 1 COMPLETE X nuevo descargable anti-duplicado: `eduardolicatero/voicebox-x-tpu` (más el vigente `felipeoctavi0/voicebox-x-tpu` si no bajó ya; desintel x-cpu y eduardolicatero x-cpu ya relanzados a QUEUED).
