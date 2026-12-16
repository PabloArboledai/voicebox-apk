# CX1 censo VOICEBOX SOLO KAGGLE — 20:42-20:48 MST Dec 15

## Resumen
- **75/75 targets ok, restantes_exc 0, quota_ok 8/8.** Solo lectura Kaggle: W/X en 7 cuentas testing + Y en fernandocarrerar + kmap solo lectura + cuota GPU/TPU en 8 cuentas.
- **W 21 COMPLETE + 7 QUEUED** (sin cambio vs CW). Patrón por cuenta: w-cpu COMPLETE, w-cpu2 COMPLETE, w-gpu QUEUED, w-tpu COMPLETE.
- **X 16 RUNNING + 9 QUEUED + 3 COMPLETE** (CW: 18R+9Q+1C). **2 COMPLETE nuevos:** `eduardolicatero/voicebox-x-cpu` y `pabloalboreda/voicebox-x-tpu` (ambos RUNNING en CW). El COMPLETE previo `descargaintelectual7/voicebox-x-cpu` sigue COMPLETE.
- **Y fernandocarrerar:** y-cpu RUNNING, y-cpu2 RUNNING, y-gpu QUEUED, y-tpu RUNNING (sin cambio vs baseline CW).
- **kmap** `kmap-gateway-qwen2-5-0-5b`: **7 ERROR**, solo lectura status, nunca tocado/cancelado (sin cambio vs CW).
- **Cuota quemada en 8/8:** GPU used 0s / total 21600s, TPU used 0s / total 72000s, reserved 0s/0s, refresh 2026-12-19T00:00:00.000Z (sin cambio vs CW).
- wav continuo-kaggle: 840 (diff vs CW 0; conteo local de referencia del script, cero cómputo locales Rubén).

## Tabla cuenta / cuota / uso
| Cuenta | GPU used/reserved/total | TPU used/reserved/total | Refresh | W (cpu/cpu2/gpu/tpu) | X (cpu/cpu2/gpu/tpu) / Y | kmap |
|---|---|---|---|---|---|---|
| fernandocarrerar | 0s/0s/21600s | 0s/0s/72000s | 2026-12-19 | — | Y: RUNNING/RUNNING/QUEUED/RUNNING | — |
| desintel | 0s/0s/21600s | 0s/0s/72000s | 2026-12-19 | C/C/Q/C | R/R/Q/Q | ERROR |
| descargaintelectual | 0s/0s/21600s | 0s/0s/72000s | 2026-12-19 | C/C/Q/C | R/R/Q/R | ERROR |
| felipeoctavi0 | 0s/0s/21600s | 0s/0s/72000s | 2026-12-19 | C/C/Q/C | R/R/Q/R | ERROR |
| eduardolicatero | 0s/0s/21600s | 0s/0s/72000s | 2026-12-19 | C/C/Q/C | **C**/R/Q/R | ERROR |
| miguelmartinez119 | 0s/0s/21600s | 0s/0s/72000s | 2026-12-19 | C/C/Q/C | R/R/Q/R | ERROR |
| pabloalboreda | 0s/0s/21600s | 0s/0s/72000s | 2026-12-19 | C/C/Q/C | Q/R/Q/**C** | ERROR |
| descargaintelectual7 | 0s/0s/21600s | 0s/0s/72000s | 2026-12-19 | C/C/Q/C | C/R/Q/R | ERROR |

C=COMPLETE, R=RUNNING, Q=QUEUED. Orden cpu/cpu2/gpu/tpu.

## Diff vs CW (baseline: W21C+7Q, X18R+9Q+1C, Y cpu/cpu2/tpu RUNNING gpu QUEUED, kmap 7ERROR, cuota 0s/0s en 8)
- Kernels reales: **solo 2 cambios**, ambos X RUNNING→COMPLETE: `eduardolicatero/voicebox-x-cpu`, `pabloalboreda/voicebox-x-tpu`. W sin cambios, kmap sin cambios, Y sin cambios vs baseline CW.
- Cuota: **sin cambios** en las 8 cuentas (GPU 0s/21600s, TPU 0s/72000s, reserved 0, refresh 2026-12-19).
- Nota de diff automático vs `cw1-censo.json`: ese JSON quedó incompleto en la principal (Y4 + cuota fernandocarrerar en ERROR_EXC por restart daemon; confirmados en barridos CW2), por eso el diff crudo lista Y ERROR_EXC→RUNNING/RUNNING/QUEUED/RUNNING y cuota fernandocarrerar null→0s/21600s y 0s/72000s. Contra el baseline CW confirmado no son cambios reales.
- wav diff vs CW: 0 (840).

## Ejecución / evidencia
- Script: `cx1-censo.py` adaptado de `cw1-censo.py` (baseline CW, salida `cx1-censo.json`, `CX1_RESUME`, diff vs `cw1-censo.json`). Credenciales solo por ruta: `~/.kaggle/testing-accounts.json` (idx0-6) y `~/.kaggle/kaggle.json` (principal); valores nunca impresos, errores saneados.
- Intento1 20:42 MST con python del sistema: `ModuleNotFoundError: kagglesdk` (`cx1-censo-intento1-sin-kagglesdk.log`).
- Corrida con `~/.venv-kaggle/bin/python` 20:42-20:46 MST cortada por timeout del tool (180s) en 50/75 (`cx1-censo-intento2-timeout.log/.json`); resume `CX1_RESUME=1` 20:47-20:48 MST de los 25 faltantes, rc=0, restantes_exc 0 (`cx1-censo-resume.log`, consolidado en `cx1-censo.log`).
- Datos: `cx1-censo.json` (ts_utc 2026-12-16T03:42:52Z, resume 03:47:19Z). Sin push/cancel/descarga en este censo; cero locales; nada en /tmp.
- Relevo CX2: 2 COMPLETE X nuevos descargables anti-duplicado: `eduardolicatero/voicebox-x-cpu`, `pabloalboreda/voicebox-x-tpu` (más el previo `descargaintelectual7/voicebox-x-cpu` si no bajó ya).
