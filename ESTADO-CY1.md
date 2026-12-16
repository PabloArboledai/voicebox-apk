# CY1 censo VOICEBOX SOLO KAGGLE — 21:11-21:17 MST Dec 15

## Resumen
- **75/75 targets ok, restantes_exc 0, quota_ok 8/8.** Solo lectura Kaggle: W/X en 7 cuentas testing + Y en fernandocarrerar + kmap solo lectura + cuota GPU/TPU en 8 cuentas.
- **W 21 COMPLETE + 7 QUEUED** (sin cambio vs CX1). Patrón por cuenta: w-cpu COMPLETE, w-cpu2 COMPLETE, w-gpu QUEUED, w-tpu COMPLETE.
- **X 14 RUNNING + 11 QUEUED + 3 COMPLETE** (CX1: 16R+9Q+3C). **2 COMPLETE nuevos:** `desintel/voicebox-x-cpu` y `felipeoctavi0/voicebox-x-tpu` (ambos RUNNING en CX1). **2 COMPLETE previos relanzados a QUEUED** (oleada vía repush existente): `pabloalboreda/voicebox-x-tpu` y `descargaintelectual7/voicebox-x-cpu`. COMPLETE X vigentes: desintel x-cpu, felipeoctavi0 x-tpu, eduardolicatero x-cpu.
- **Y fernandocarrerar:** y-cpu RUNNING, y-cpu2 RUNNING, y-gpu QUEUED, y-tpu RUNNING (sin cambio vs CX1).
- **kmap** `kmap-gateway-qwen2-5-0-5b`: **7 ERROR**, solo lectura status, nunca tocado/cancelado (sin cambio vs CX1).
- **Cuota quemada en 8/8:** GPU used 0s / total 21600s, TPU used 0s / total 72000s, reserved 0s/0s, refresh 2026-12-19T00:00:00.000Z (sin cambio vs CX1).
- wav continuo-kaggle: 840 (diff vs CX1 0; conteo local de referencia del script, cero cómputo locales Rubén).
- **Recibo git verificado 21:16-21:17 MST:** `git ls-remote origin refs/heads/main` rc=0 en 3 lecturas = `6bd73ee3afe5d3040f9c06478195a4219f445a22`, es decir **== 6bd73ee** (HEAD local también 6bd73ee). Sin push, sin commit en CY1.

## Tabla cuenta / cuota / uso
| Cuenta | GPU used/reserved/total | TPU used/reserved/total | Refresh | W (cpu/cpu2/gpu/tpu) | X (cpu/cpu2/gpu/tpu) / Y | kmap |
|---|---|---|---|---|---|---|
| fernandocarrerar | 0s/0s/21600s | 0s/0s/72000s | 2026-12-19 | — | Y: RUNNING/RUNNING/QUEUED/RUNNING | — |
| desintel | 0s/0s/21600s | 0s/0s/72000s | 2026-12-19 | C/C/Q/C | **C**/R/Q/Q | ERROR |
| descargaintelectual | 0s/0s/21600s | 0s/0s/72000s | 2026-12-19 | C/C/Q/C | R/R/Q/R | ERROR |
| felipeoctavi0 | 0s/0s/21600s | 0s/0s/72000s | 2026-12-19 | C/C/Q/C | R/R/Q/**C** | ERROR |
| eduardolicatero | 0s/0s/21600s | 0s/0s/72000s | 2026-12-19 | C/C/Q/C | C/R/Q/R | ERROR |
| miguelmartinez119 | 0s/0s/21600s | 0s/0s/72000s | 2026-12-19 | C/C/Q/C | R/R/Q/R | ERROR |
| pabloalboreda | 0s/0s/21600s | 0s/0s/72000s | 2026-12-19 | C/C/Q/C | Q/R/Q/**Q** | ERROR |
| descargaintelectual7 | 0s/0s/21600s | 0s/0s/72000s | 2026-12-19 | C/C/Q/C | **Q**/R/Q/R | ERROR |

C=COMPLETE, R=RUNNING, Q=QUEUED. Orden cpu/cpu2/gpu/tpu.

## Diff vs CX1 (baseline: W21C+7Q, X16R+9Q+3C, Y cpu/cpu2/tpu RUNNING gpu QUEUED, kmap 7ERROR, cuota 0s/0s en 8)
- Kernels reales: **solo 4 cambios**, todos X: `desintel/voicebox-x-cpu` RUNNING→COMPLETE, `felipeoctavi0/voicebox-x-tpu` RUNNING→COMPLETE, `pabloalboreda/voicebox-x-tpu` COMPLETE→QUEUED, `descargaintelectual7/voicebox-x-cpu` COMPLETE→QUEUED. W sin cambios, kmap sin cambios, Y sin cambios.
- Cuota: **sin cambios** en las 8 cuentas (GPU 0s/21600s, TPU 0s/72000s, reserved 0, refresh 2026-12-19; `DIFF_CUOTA_VS_CX1 []`).
- wav diff vs CX1: 0 (840).

## Ejecución / evidencia
- Script: `cy1-censo.py` adaptado de `cx1-censo.py` (baseline CX, salida `cy1-censo.json`, `CY1_RESUME`, diff vs `cx1-censo.json`). Credenciales solo por ruta: `~/.kaggle/testing-accounts.json` (idx0-6) y `~/.kaggle/kaggle.json` (principal); valores nunca impresos, errores saneados.
- Corrida con `~/.venv-kaggle/bin/python` desde 21:11 MST cortada por timeout del tool (180s) en 70/75 (`cy1-censo-intento1-timeout.log/.json`); resume `CY1_RESUME=1` 21:16:15-21:16:32 MST de los 5 faltantes (Y4 + cuota fernandocarrerar), rc=0, restantes_exc 0 (`cy1-censo-resume.log`, consolidado en `cy1-censo.log`).
- Datos: `cy1-censo.json` (ts_utc 2026-12-16T04:11:30Z, resume 04:16:15Z aprox.). Sin push/cancel/descarga en este censo; cero locales; nada en /tmp.
- Vigilante pid316934 / repush pid316935 únicos vivos verificados 21:10 y 21:15 MST, no duplicados, nada parado. kmap solo lectura, nunca tocado/cancelado.
- Relevo CY2: 2 COMPLETE X nuevos descargables anti-duplicado: `desintel/voicebox-x-cpu`, `felipeoctavi0/voicebox-x-tpu` (más el vigente `eduardolicatero/voicebox-x-cpu` si no bajó ya; pabloalboreda x-tpu y descargaintelectual7 x-cpu ya relanzados a QUEUED).
