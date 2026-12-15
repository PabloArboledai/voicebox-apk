# BZ1 censo VOICEBOX SOLO KAGGLE — 05:59 MST Dec 15

**Novedad: 🟡 avance de cola sin COMPLETE nuevos en X.** X pasa de 0C+11R+17Q (BY) a **0C+16R+12Q** (+5R/−5Q). Cero cómputo en locales de Rubén, solo lectura Kaggle, kmap intacto solo lectura (nunca cancelar), cero push/cancel/descarga Kaggle, credenciales solo por ruta `~/.kaggle/testing-accounts.json` (valores nunca impresos), nada parado, vigilante/repush sin duplicar.

- Método: `by1-censo.py` adaptado a `bz1-censo.py` (diff revisado: solo BZ1/bz1, salida `bz1-censo.json`, diff repuntado a `by1-censo.json`/`diff_vs_by1`/`DIFF_VS_BY1`; no apunta a sí mismo). `py_compile` OK con `~/.venv-kaggle/bin/python`, concurrencia 10, targets 70 = W28+X28+kmap7+cuota7.
- Intento 1: START 05:34:23 MST, matado por timeout de herramienta (~180 s) sin proceso vivo; parcial guardado como `bz1-censo-intento1.log/json`, no usado como censo. Corrida válida en background (pid 326206): START **05:38:49 MST**, ronda 1 targets=70, ronda 2 retry 7 (kmap ERROR), `CENSO_BZ1_DONE 1207.6 s`, END **05:58:59 MST rc=0**. Lecturas repartidas 05:38–05:58 MST, no foto instantánea. Evidencia: `bz1-censo.log` + `bz1-censo.json` (`diff_vs_by1` 5 cambios).
- Resumen: **W 21 COMPLETE + 7 QUEUED** (w-gpu QUEUED 7/7) · **X 0 COMPLETE + 16 RUNNING + 12 QUEUED** (x-gpu QUEUED 7/7) · W+X 21C+16R+19Q · **kmap 7 ERROR** solo lectura · cuota OK 7/7.
- 🔥 Cuota quemada GPU/TPU: **0s/0s en 7/7** (GPU 0s/21600s reserved 0s; TPU 0s/72000s reserved 0s), refresh **2026-12-19T00:00:00.000Z** en 7/7. GPU sigue sin ceder: w-gpu y x-gpu QUEUED 14/14 con cuota intacta.
- Vigilante pid4554 / repush pid5329 únicos vivos al inicio (05:33 MST) y al cierre (06:00 MST, etime ~1:39); no duplicados, nada parado.

## Tabla por cuenta (W: cpu/cpu2/gpu/tpu · X: cpu/cpu2/gpu/tpu)

| Cuenta | W | X | kmap | Cuota GPU usada/reservada | Cuota TPU usada/reservada | Refresh |
|---|---|---|---|---|---|---|
| desintel | C/C/Q/C | R/Q/Q/R | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| descargaintelectual | C/C/Q/C | Q/R/Q/R | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| felipeoctavi0 | C/C/Q/C | Q/R/Q/R | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| eduardolicatero | C/C/Q/C | R/R/Q/R | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| miguelmartinez119 | C/C/Q/C | Q/R/Q/R | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| pabloalboreda | C/C/Q/C | R/R/Q/R | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| descargaintelectual7 | C/C/Q/C | R/R/Q/Q | ERROR | 0s/0s | 0s/0s | 2026-12-19 |

C=COMPLETE, R=RUNNING, Q=QUEUED.

## Diff vs BY

| Serie | BY (censo BY1/cierre) | BZ1 | Cambio |
|---|---|---|---|
| W (28) | 21C+7Q | 21C+7Q | sin cambio |
| X (28) | 0C+11R+17Q | 0C+16R+12Q | +5R/−5Q, sin COMPLETE nuevo |
| kmap (7) | 7 ERROR | 7 ERROR | sin cambio, solo lectura, intacto |
| Cuota GPU/TPU quemada (7) | 0s/0s, refresh 2026-12-19 | 0s/0s, refresh 2026-12-19 | sin cambio |

Cambios individuales vs `by1-censo.json` (5, todos QUEUED→RUNNING): `desintel voicebox-x-cpu`, `descargaintelectual voicebox-x-cpu2`, `descargaintelectual voicebox-x-tpu`, `miguelmartinez119 voicebox-x-cpu2`, `pabloalboreda voicebox-x-cpu2`. Ningún COMPLETE nuevo en X; ningún retroceso.

Relevo: próximos COMPLETE entre los 16 X RUNNING; GPU (14 QUEUED) sigue sin arrancar pese a cuota 0s quemada.
