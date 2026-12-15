# ESTADO-CL1 — censo VOICEBOX solo Kaggle
- 2026-12-15 12:43–13:00 MST (censo 19:43:39Z, 987,7 s, rc=0). Adaptación `ck1-censo.py` → `cl1-censo.py` (solo renombres cl1 + diff vs `ck1-censo.json`), `py_compile` OK. Ejecutado con `~/.venv-kaggle/bin/python`.
- Solo lectura Kaggle: status W/X 28+28, kmap 7 solo lectura (nunca tocar/cancelar), cuota por cuenta. Credenciales solo por ruta `~/.kaggle/testing-accounts.json`, valores nunca impresos (verificado: 0 coincidencias del prefijo de token en log/json/py). Cero cómputo en locales de Rubén. Sin push a Kaggle ni a GitHub. Vigilante/repush pid3367/3368 únicos, vivos al cierre 13:00 MST, no duplicados.
- Baseline CK 12:38 MST: wav840, W21C+7Q, X1C+9R+18Q, kmap 7ERROR solo lectura, cuota quemada GPU/TPU 0s/0s 7/7 refresh 2026-12-19.

## Resultado CL1
- **W: 21 COMPLETE + 7 QUEUED** (sin cambio vs CK1). Los 7 QUEUED son `voicebox-w-gpu` en las 7 cuentas.
- **X: 1 COMPLETE + 7 RUNNING + 20 QUEUED** (CK1: 1C+9R+18Q). W+X: 22C+7R+27Q.
- **kmap: 7 ERROR** solo lectura, intacto, igual que CK1 (2 rondas de lectura, mismo resultado).
- **Cuota quemada: GPU 0s/21600s reserved 0s, TPU 0s/72000s reserved 0s en 7/7**, refresh `2026-12-19T00:00:00.000Z`. `w/x-gpu` QUEUED 14/14: GPU sigue sin ceder.
- X COMPLETE (1): `miguelmartinez119 x-cpu` (en CK1 era `miguelmartinez119 x-tpu`).
- X RUNNING (7): `desintel x-tpu`, `descargaintelectual x-cpu`, `felipeoctavi0 x-cpu`, `felipeoctavi0 x-cpu2`, `eduardolicatero x-cpu2`, `pabloalboreda x-cpu`, `descargaintelectual7 x-tpu`.

## Tabla por cuenta
| Cuenta | W cpu/cpu2/gpu/tpu | X cpu/cpu2/gpu/tpu | kmap | Cuota GPU usada/reservada | Cuota TPU usada/reservada |
|---|---|---|---|---|---|
| desintel | C/C/Q/C | Q/Q/Q/R | ERROR | 0s/0s de 21600s | 0s/0s de 72000s |
| descargaintelectual | C/C/Q/C | R/Q/Q/Q | ERROR | 0s/0s de 21600s | 0s/0s de 72000s |
| felipeoctavi0 | C/C/Q/C | R/R/Q/Q | ERROR | 0s/0s de 21600s | 0s/0s de 72000s |
| eduardolicatero | C/C/Q/C | Q/R/Q/Q | ERROR | 0s/0s de 21600s | 0s/0s de 72000s |
| miguelmartinez119 | C/C/Q/C | C/Q/Q/Q | ERROR | 0s/0s de 21600s | 0s/0s de 72000s |
| pabloalboreda | C/C/Q/C | R/Q/Q/Q | ERROR | 0s/0s de 21600s | 0s/0s de 72000s |
| descargaintelectual7 | C/C/Q/C | Q/Q/Q/R | ERROR | 0s/0s de 21600s | 0s/0s de 72000s |

(C=COMPLETE, R=RUNNING, Q=QUEUED; refresh de cuota 2026-12-19 en las 7.)

## Diff vs CK1 (3 cambios, todos en X)
| Cuenta | Kernel | CK1 → CL1 |
|---|---|---|
| desintel | voicebox-x-cpu2 | RUNNING → QUEUED (oleada, salió de RUNNING) |
| miguelmartinez119 | voicebox-x-cpu | RUNNING → COMPLETE |
| miguelmartinez119 | voicebox-x-tpu | COMPLETE → QUEUED (oleada, salió de COMPLETE) |

- Neto vs CK1: X COMPLETE 1→1 (0), RUNNING 9→7 (−2), QUEUED 18→20 (+2). W, kmap y cuota idénticos a CK1.
- Evidencia: `cl1-censo.py`, `cl1-censo.log` (`CENSO_CL1_DONE 987.7 s restantes 7`, los 7 restantes = kmap ERROR reintentado en ronda 2; START 12:43:36 / END 13:00:07 MST, rc=0), `cl1-censo.json` (`diff_vs_ck1` con los 3 cambios).
