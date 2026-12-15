# ESTADO-CK1 — censo VOICEBOX solo Kaggle
- 2026-12-15 12:16–12:30 MST (censo 19:16:08Z, 886,5 s, rc=0). Adaptación `cj1-censo.py` → `ck1-censo.py` (solo renombres ck1 + diff vs `cj1-censo.json`), `py_compile` OK. Ejecutado con `~/.venv-kaggle/bin/python`.
- Solo lectura Kaggle: status W/X 28+28, kmap 7 solo lectura (nunca tocar/cancelar), cuota por cuenta. Credenciales solo por ruta `~/.kaggle/testing-accounts.json`, valores nunca impresos (verificado: 0 coincidencias del prefijo de token en log/json). Cero cómputo en locales de Rubén. Sin commit/push.
- Baseline CJ (`0e4771b`): wav840, bytes912947296, markers33, espera2, W21C+7Q, X3C+7R+18Q, kmap 7ERROR solo lectura, cuota GPU/TPU 0s/0s 7/7 refresh 2026-12-19.

## Resultado CK1
- **W: 21 COMPLETE + 7 QUEUED** (sin cambio vs CJ). Los 7 QUEUED son `voicebox-w-gpu` en las 7 cuentas.
- **X: 1 COMPLETE + 9 RUNNING + 18 QUEUED** (CJ: 3C+7R+18Q). W+X: 22C+9R+25Q.
- **kmap: 7 ERROR** solo lectura, intacto, igual que CJ (2 rondas de lectura, mismo resultado).
- **Cuota quemada: GPU 0s/21600s reserved 0s, TPU 0s/72000s reserved 0s en 7/7**, refresh `2026-12-19T00:00:00.000Z`. `w/x-gpu` QUEUED 14/14: GPU sigue sin ceder.
- X COMPLETE (1): `miguelmartinez119 x-tpu`.
- X RUNNING (9): `desintel x-cpu2`, `desintel x-tpu`, `descargaintelectual x-cpu`, `felipeoctavi0 x-cpu`, `felipeoctavi0 x-cpu2`, `eduardolicatero x-cpu2`, `miguelmartinez119 x-cpu`, `pabloalboreda x-cpu`, `descargaintelectual7 x-tpu`.

## Tabla por cuenta
| Cuenta | W cpu/cpu2/gpu/tpu | X cpu/cpu2/gpu/tpu | kmap | Cuota GPU usada/reservada | Cuota TPU usada/reservada |
|---|---|---|---|---|---|
| desintel | C/C/Q/C | Q/R/Q/R | ERROR | 0s/0s de 21600s | 0s/0s de 72000s |
| descargaintelectual | C/C/Q/C | R/Q/Q/Q | ERROR | 0s/0s de 21600s | 0s/0s de 72000s |
| felipeoctavi0 | C/C/Q/C | R/R/Q/Q | ERROR | 0s/0s de 21600s | 0s/0s de 72000s |
| eduardolicatero | C/C/Q/C | Q/R/Q/Q | ERROR | 0s/0s de 21600s | 0s/0s de 72000s |
| miguelmartinez119 | C/C/Q/C | R/Q/Q/C | ERROR | 0s/0s de 21600s | 0s/0s de 72000s |
| pabloalboreda | C/C/Q/C | R/Q/Q/Q | ERROR | 0s/0s de 21600s | 0s/0s de 72000s |
| descargaintelectual7 | C/C/Q/C | Q/Q/Q/R | ERROR | 0s/0s de 21600s | 0s/0s de 72000s |

(C=COMPLETE, R=RUNNING, Q=QUEUED; refresh de cuota 2026-12-19 en las 7.)

## Diff vs CJ (7 cambios, todos en X)
| Cuenta | Kernel | CJ → CK1 |
|---|---|---|
| desintel | voicebox-x-tpu | QUEUED → RUNNING |
| felipeoctavi0 | voicebox-x-cpu2 | QUEUED → RUNNING |
| eduardolicatero | voicebox-x-cpu2 | QUEUED → RUNNING |
| miguelmartinez119 | voicebox-x-cpu2 | COMPLETE → QUEUED (oleada, salió de COMPLETE) |
| miguelmartinez119 | voicebox-x-tpu | RUNNING → COMPLETE |
| pabloalboreda | voicebox-x-cpu2 | COMPLETE → QUEUED (oleada, salió de COMPLETE) |
| descargaintelectual7 | voicebox-x-cpu2 | COMPLETE → QUEUED (oleada, salió de COMPLETE) |

- Neto vs CJ: X COMPLETE 3→1 (−2), RUNNING 7→9 (+2), QUEUED 18→18 (3 C→Q, 1 R→C, 3 Q→R). W, kmap y cuota idénticos a CJ.
- Evidencia: `ck1-censo.py`, `ck1-censo.log` (`CENSO_CK1_DONE 886.5 s restantes 7`, los 7 restantes = kmap ERROR reintentado en ronda 2), `ck1-censo.json` (`diff_vs_cj1` con los 7 cambios).
