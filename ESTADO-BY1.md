# BY1 censo VOICEBOX SOLO KAGGLE — 05:07 MST Dec 15

**Novedad: 🟡 avance de cola sin COMPLETE nuevos.** X pasa de 0C+8R+20Q (censo BX1) a **0C+11R+17Q**; es el mismo agregado que el tercer barrido/cierre BX2 (0C/11R/17Q), así que vs cierre BX no hay novedad agregada. Cero cómputo en locales de Rubén, solo lectura Kaggle, kmap intacto solo lectura, cero push/cancel/descarga Kaggle, credenciales solo por ruta `~/.kaggle/testing-accounts.json` (valores nunca impresos).

- Método: `bx1-censo.py` adaptado a `by1-censo.py` por sed (`bx1→by1`/`BX1→BY1`, diff repuntado a `bx1-censo.json`/`diff_vs_bx1`/`DIFF_VS_BX1`); diff revisado, no apunta a sí mismo. `py_compile` OK con `~/.venv-kaggle/bin/python`, concurrencia 10. (Intento previo con `python3` del sistema: rc=1 `ModuleNotFoundError: kagglesdk`, sin llamadas a Kaggle; corrida válida con el venv.)
- Corrida única: START 04:56:42 MST, ronda 1 targets=70 (56 W/X + 7 kmap + 7 cuota), ronda 2 retry 7 (kmap ERROR), `CENSO_BY1_DONE 666.3 s`, END 05:07:50 MST **rc=0**. Lecturas repartidas 04:56–05:07 MST, no foto instantánea. Evidencia: `by1-censo.log` + `by1-censo.json` (`diff_vs_bx1` 3 cambios).
- Resumen: **W 21 COMPLETE + 7 QUEUED** (w-gpu QUEUED 7/7) · **X 0 COMPLETE + 11 RUNNING + 17 QUEUED** (x-gpu QUEUED 7/7) · W+X 21C+11R+24Q · **kmap 7 ERROR** solo lectura · cuota OK 7/7.
- 🔥 Cuota quemada GPU/TPU: **0s/0s en 7/7** (GPU 0s/21600s reserved 0s; TPU 0s/72000s reserved 0s), refresh **2026-12-19T00:00:00Z** en 7/7. GPU sigue sin ceder: w-gpu y x-gpu QUEUED 14/14 con cuota intacta.

## Tabla por cuenta (W: cpu/cpu2/gpu/tpu · X: cpu/cpu2/gpu/tpu)

| Cuenta | W | X | kmap | Cuota GPU usada/reservada | Cuota TPU usada/reservada | Refresh |
|---|---|---|---|---|---|---|
| desintel | C/C/Q/C | Q/Q/Q/R | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| descargaintelectual | C/C/Q/C | Q/Q/Q/Q | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| felipeoctavi0 | C/C/Q/C | Q/R/Q/R | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| eduardolicatero | C/C/Q/C | R/R/Q/R | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| miguelmartinez119 | C/C/Q/C | Q/Q/Q/R | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| pabloalboreda | C/C/Q/C | R/Q/Q/R | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| descargaintelectual7 | C/C/Q/C | R/R/Q/Q | ERROR | 0s/0s | 0s/0s | 2026-12-19 |

C=COMPLETE, R=RUNNING, Q=QUEUED.

## Diff vs BX

| Serie | BX1 censo | Cierre BX2 | BY1 | Cambio |
|---|---|---|---|---|
| W (28) | 21C+7Q | 21C+7Q | 21C+7Q | sin cambio |
| X (28) | 0C+8R+20Q | 0C+11R+17Q | 0C+11R+17Q | +3R/−3Q vs BX1; igual agregado vs cierre BX2 |
| kmap (7) | 7 ERROR | 7 ERROR | 7 ERROR | sin cambio, solo lectura |
| Cuota GPU/TPU quemada (7) | 0s/0s, refresh 2026-12-19 | 0s/0s | 0s/0s, refresh 2026-12-19 | sin cambio |

Cambios individuales vs `bx1-censo.json` (3, todos QUEUED→RUNNING): `miguelmartinez119 voicebox-x-tpu`, `pabloalboreda voicebox-x-tpu`, `descargaintelectual7 voicebox-x-cpu2`. Ningún COMPLETE nuevo en X; ningún retroceso.

Relevo: próximos COMPLETE entre los 11 X RUNNING; GPU (14 QUEUED) sigue sin arrancar pese a cuota 0s quemada.
