# ESTADO-CJ1 — censo VOICEBOX solo Kaggle
- 2026-12-15 11:45–11:56 MST (censo 18:47:17Z, 558,4 s, rc=0). Adaptación `ci1-censo.py` → `cj1-censo.py` (solo renombres cj1 + diff vs `ci1-censo.json`), `py_compile` OK. Ejecutado con `~/.venv-kaggle/bin/python` (el `python3` del sistema no tiene `kagglesdk`: primer intento rc=1 `ModuleNotFoundError`, sin tocar Kaggle).
- Solo lectura Kaggle: status W/X 28+28, kmap 7 solo lectura (nunca tocar/cancelar), cuota por cuenta. Credenciales solo por ruta `~/.kaggle/testing-accounts.json`, valores nunca impresos (verificado: 0 coincidencias del prefijo de token en log/json). Cero cómputo en locales de Rubén.
- Baseline CI (`ba1a666`): X1C+9R+18Q, W21C+7Q, kmap 7ERROR, cuota GPU/TPU 0s/0s 7/7.

## Resultado CJ1
- **W: 21 COMPLETE + 7 QUEUED** (sin cambio vs CI). Los 7 QUEUED son `voicebox-w-gpu` en las 7 cuentas.
- **X: 3 COMPLETE + 7 RUNNING + 18 QUEUED** (CI: 1C+9R+18Q). W+X: 24C+7R+25Q.
- **kmap: 7 ERROR** solo lectura, intacto, igual que CI (2 rondas de lectura, mismo resultado).
- **Cuota quemada: GPU 0s/21600s reserved 0s, TPU 0s/72000s reserved 0s en 7/7**, refresh `2026-12-19T00:00:00.000Z`. `w/x-gpu` QUEUED 14/14: GPU sigue sin ceder.
- X COMPLETE (3, todos `x-cpu2`): `miguelmartinez119`, `pabloalboreda`, `descargaintelectual7`.
- X RUNNING (7): `desintel x-cpu2`, `descargaintelectual x-cpu`, `felipeoctavi0 x-cpu`, `miguelmartinez119 x-cpu`, `miguelmartinez119 x-tpu`, `pabloalboreda x-cpu`, `descargaintelectual7 x-tpu`.

## Tabla por cuenta
| Cuenta | W cpu/cpu2/gpu/tpu | X cpu/cpu2/gpu/tpu | kmap | Cuota GPU usada/reservada | Cuota TPU usada/reservada |
|---|---|---|---|---|---|
| desintel | C/C/Q/C | Q/R/Q/Q | ERROR | 0s/0s de 21600s | 0s/0s de 72000s |
| descargaintelectual | C/C/Q/C | R/Q/Q/Q | ERROR | 0s/0s de 21600s | 0s/0s de 72000s |
| felipeoctavi0 | C/C/Q/C | R/Q/Q/Q | ERROR | 0s/0s de 21600s | 0s/0s de 72000s |
| eduardolicatero | C/C/Q/C | Q/Q/Q/Q | ERROR | 0s/0s de 21600s | 0s/0s de 72000s |
| miguelmartinez119 | C/C/Q/C | R/C/Q/R | ERROR | 0s/0s de 21600s | 0s/0s de 72000s |
| pabloalboreda | C/C/Q/C | R/C/Q/Q | ERROR | 0s/0s de 21600s | 0s/0s de 72000s |
| descargaintelectual7 | C/C/Q/C | Q/C/Q/R | ERROR | 0s/0s de 21600s | 0s/0s de 72000s |

(C=COMPLETE, R=RUNNING, Q=QUEUED; refresh de cuota 2026-12-19 en las 7.)

## Diff vs CI (5 cambios, todos en X)
| Cuenta | Kernel | CI → CJ1 |
|---|---|---|
| descargaintelectual | voicebox-x-cpu2 | COMPLETE → QUEUED (oleada, salió de COMPLETE) |
| miguelmartinez119 | voicebox-x-cpu2 | RUNNING → COMPLETE |
| pabloalboreda | voicebox-x-cpu | QUEUED → RUNNING |
| pabloalboreda | voicebox-x-cpu2 | RUNNING → COMPLETE |
| descargaintelectual7 | voicebox-x-cpu2 | RUNNING → COMPLETE |

- Neto vs CI: X COMPLETE 1→3 (+2), RUNNING 9→7 (−2), QUEUED 18→18. W, kmap y cuota idénticos a CI.
- Evidencia: `cj1-censo.py`, `cj1-censo.log` (`CENSO_CJ1_DONE 558.4 s restantes 7`, los 7 restantes = kmap ERROR reintentado en ronda 2), `cj1-censo.json` (`diff_vs_ci1` con los 5 cambios).
