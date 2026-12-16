# CT1 censo VOICEBOX SOLO KAGGLE — solo lectura (15 dic 2026, ~18:43–18:49 MST)

- Método: `ct1-censo.py` adaptado de `cs1-censo.py` (`sed CS1->CT1, cs1->ct1`; diff/baseline ajustados a `cs1-censo.json`/baseline CS), ejecutado con `~/.venv-kaggle/bin/python`. 75 targets: 7 cuentas testing × (W4+X4+kmap+cuota) + principal fernandocarrerar × (Y4+cuota).
- Evidencia: intento 1 cortado por timeout de herramienta (~180 s, 62/75 ok, log `ct1-censo-intento1-timeout.log`); reanudado `CT1_RESUME=1` con 13 targets restantes, **rc=0**, `CENSO_CT1_DONE 35.7 s restantes_exc 0` (duración del resume; ts inicio 2026-12-16T01:43:58Z, resume 2026-12-16T01:48:40Z). Log completo `ct1-censo.log`, datos `ct1-censo.json`.
- Reglas: cero cómputo en locales de Rubén, kmap solo status (nunca tocar/cancelar), sin push/descarga/cancel, credenciales solo por ruta `~/.kaggle/*` (valores nunca impresos), nada en `/tmp`.

## Resumen CT1 vs baseline CS

| Métrica | CS (baseline) | CT1 | Diff |
|---|---|---|---|
| wav continuo-kaggle | 840 | 840 (reconteo 840) | 0 |
| W (28) | 21 COMPLETE + 7 QUEUED | 21 COMPLETE + 7 QUEUED | sin cambio |
| X (28) | 10 RUNNING + 18 QUEUED + 0 COMPLETE | **11 RUNNING + 16 QUEUED + 1 COMPLETE** | +1R, −2Q, +1C |
| Y fernandocarrerar (4) | QUEUED 4/4 | QUEUED 4/4 | sin cambio |
| kmap solo lectura (7) | ERROR 7 | ERROR 7 | sin cambio |
| Cuota ok | 8/8, quemada 0s/0s | 8/8, quemada 0s/0s | `DIFF_CUOTA_VS_CS1 []` |

Diff exacto vs CS1 (`DIFF_VS_CS1`, 3 cambios, todos en X):
- `desintel voicebox-x-tpu RUNNING -> COMPLETE` ← **nuevo COMPLETE descargable para CT2**
- `descargaintelectual voicebox-x-cpu QUEUED -> RUNNING`
- `descargaintelectual7 voicebox-x-tpu QUEUED -> RUNNING`
- `WAV_DIFF_VS_CS1 0`

## Tabla W/X/kmap por cuenta (7 testing) + Y principal

| Cuenta | W | X | kmap |
|---|---|---|---|
| desintel | w-cpu=COMPLETE, w-cpu2=COMPLETE, w-gpu=QUEUED, w-tpu=COMPLETE | x-cpu=RUNNING, x-cpu2=QUEUED, x-gpu=QUEUED, **x-tpu=COMPLETE** | ERROR |
| descargaintelectual | w-cpu=COMPLETE, w-cpu2=COMPLETE, w-gpu=QUEUED, w-tpu=COMPLETE | x-cpu=RUNNING, x-cpu2=QUEUED, x-gpu=QUEUED, x-tpu=RUNNING | ERROR |
| felipeoctavi0 | w-cpu=COMPLETE, w-cpu2=COMPLETE, w-gpu=QUEUED, w-tpu=COMPLETE | x-cpu=QUEUED, x-cpu2=QUEUED, x-gpu=QUEUED, x-tpu=RUNNING | ERROR |
| eduardolicatero | w-cpu=COMPLETE, w-cpu2=COMPLETE, w-gpu=QUEUED, w-tpu=COMPLETE | x-cpu=RUNNING, x-cpu2=QUEUED, x-gpu=QUEUED, x-tpu=RUNNING | ERROR |
| miguelmartinez119 | w-cpu=COMPLETE, w-cpu2=COMPLETE, w-gpu=QUEUED, w-tpu=COMPLETE | x-cpu=RUNNING, x-cpu2=QUEUED, x-gpu=QUEUED, x-tpu=RUNNING | ERROR |
| pabloalboreda | w-cpu=COMPLETE, w-cpu2=COMPLETE, w-gpu=QUEUED, w-tpu=COMPLETE | x-cpu=QUEUED, x-cpu2=QUEUED, x-gpu=QUEUED, x-tpu=RUNNING | ERROR |
| descargaintelectual7 | w-cpu=COMPLETE, w-cpu2=COMPLETE, w-gpu=QUEUED, w-tpu=COMPLETE | x-cpu=RUNNING, x-cpu2=QUEUED, x-gpu=QUEUED, x-tpu=RUNNING | ERROR |
| fernandocarrerar (principal) | Y: y-cpu=QUEUED, y-cpu2=QUEUED, y-gpu=QUEUED, y-tpu=QUEUED | — | — |

Conteos: W COMPLETE21/QUEUED7; X RUNNING11/QUEUED16/COMPLETE1; W+X COMPLETE22/QUEUED23/RUNNING11; Y QUEUED4; kmap ERROR7; cuota_ok 8/8.

## Tabla cuota 8 cuentas (quemada/total, reserved, refresh)

| Cuenta | GPU quemada/total | GPU reserved | TPU quemada/total | TPU reserved | Refresh |
|---|---|---|---|---|---|
| fernandocarrerar | 0s / 21600s | 0s | 0s / 72000s | 0s | 2026-12-19T00:00:00.000Z |
| desintel | 0s / 21600s | 0s | 0s / 72000s | 0s | 2026-12-19T00:00:00.000Z |
| descargaintelectual | 0s / 21600s | 0s | 0s / 72000s | 0s | 2026-12-19T00:00:00.000Z |
| felipeoctavi0 | 0s / 21600s | 0s | 0s / 72000s | 0s | 2026-12-19T00:00:00.000Z |
| eduardolicatero | 0s / 21600s | 0s | 0s / 72000s | 0s | 2026-12-19T00:00:00.000Z |
| miguelmartinez119 | 0s / 21600s | 0s | 0s / 72000s | 0s | 2026-12-19T00:00:00.000Z |
| pabloalboreda | 0s / 21600s | 0s | 0s / 72000s | 0s | 2026-12-19T00:00:00.000Z |
| descargaintelectual7 | 0s / 21600s | 0s | 0s / 72000s | 0s | 2026-12-19T00:00:00.000Z |

Cuota quemada GPU 0s y TPU 0s, reserved 0s, en 8/8; sin diff vs CS1.
