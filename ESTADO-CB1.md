# CB1 censo VOICEBOX SOLO KAGGLE — 06:57 MST Dec 15

**Novedad: 🟢 X sube a 3 COMPLETE (neto +2 vs CA), con 3 COMPLETE nuevos y 1 retroceso.** X pasa de **1C+18R+9Q** (CA) a **3C+16R+9Q** (+2C/−2R/0Q). W sin cambio **21C+7Q**. kmap **7 ERROR** solo lectura, intacto. Cero cómputo en locales de Rubén, solo lectura Kaggle (W/X+kmap+cuota, 7 cuentas), cero push/cancel/descarga Kaggle, credenciales solo por ruta (valores nunca impresos), nada parado.

- Método: `~/.venv-kaggle/bin/python cb1-censo.py` en `~/workspace/voicebox-apk`, corrida única. START **06:49:20 MST** Dec 15, ronda 1 targets=70 (W28+X28+kmap7+cuota7), ronda 2 retry 7 (kmap ERROR), `CENSO_CB1_DONE 468.0 s restantes 7`, END **~06:57:08 MST rc=0**. Lecturas repartidas 06:49–06:57 MST, no foto instantánea. Evidencia: `cb1-censo.json` (ts_utc 2026-12-15T13:49:21Z, duracion_s 468.0) + salida de la corrida rc=0.
- Resumen: **W 21 COMPLETE + 7 QUEUED** (w-gpu QUEUED 7/7) · **X 3 COMPLETE + 16 RUNNING + 9 QUEUED** (x-gpu QUEUED 7/7) · W+X 24C+16R+16Q · **kmap 7 ERROR** solo lectura · cuota OK 7/7.
- 🟢 COMPLETE nuevos vs CA (3, todos X): `desintel voicebox-x-tpu` RUNNING→COMPLETE, `felipeoctavi0 voicebox-x-cpu2` RUNNING→COMPLETE, `eduardolicatero voicebox-x-cpu2` RUNNING→COMPLETE. W: 0 nuevos.
- 🟡 Retroceso vs CA (1): `pabloalboreda voicebox-x-cpu` COMPLETE→QUEUED (el único COMPLETE X de CA ya no figura COMPLETE; compatible con relanzamiento entre censos, el censo solo lectura no lo confirma). Otro cambio: `felipeoctavi0 voicebox-x-cpu` QUEUED→RUNNING. Total cambios individuales CA→CB: 5.
- 🔥 Cuota quemada GPU/TPU: **0s/0s en 7/7 cuentas** (GPU 0s/21600s reserved 0s; TPU 0s/72000s reserved 0s), refresh **2026-12-19T00:00:00.000Z** en 7/7. GPU sigue sin ceder: w-gpu y x-gpu QUEUED 14/14 con cuota intacta.

## Tabla por cuenta (W: cpu/cpu2/gpu/tpu · X: cpu/cpu2/gpu/tpu)

| Cuenta | W | X | kmap | Cuota GPU usada/reservada | Cuota TPU usada/reservada | Refresh |
|---|---|---|---|---|---|---|
| desintel | C/C/Q/C | R/R/Q/C | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| descargaintelectual | C/C/Q/C | Q/R/Q/R | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| felipeoctavi0 | C/C/Q/C | R/C/Q/R | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| eduardolicatero | C/C/Q/C | R/C/Q/R | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| miguelmartinez119 | C/C/Q/C | R/R/Q/R | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| pabloalboreda | C/C/Q/C | Q/R/Q/R | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| descargaintelectual7 | C/C/Q/C | R/R/Q/R | ERROR | 0s/0s | 0s/0s | 2026-12-19 |

C=COMPLETE, R=RUNNING, Q=QUEUED.

## Diff vs CA

| Serie | CA (X1C+18R+9Q, W21C+7Q, kmap 7ERROR) | CB1 | Cambio |
|---|---|---|---|
| W (28) | 21C+7Q | 21C+7Q | sin cambio, 0 COMPLETE nuevos |
| X (28) | 1C+18R+9Q | 3C+16R+9Q | +2C neto (3 nuevos, 1 retroceso) / −2R / 0Q |
| kmap (7) | 7 ERROR | 7 ERROR | sin cambio, solo lectura, intacto |
| Cuota GPU/TPU quemada (7) | 0s/0s, refresh 2026-12-19 | 0s/0s, refresh 2026-12-19 | sin cambio |

Relevo: CB2 a descargar los 3 COMPLETE X nuevos (`desintel voicebox-x-tpu`, `felipeoctavi0 voicebox-x-cpu2`, `eduardolicatero voicebox-x-cpu2`); ojo al retroceso `pabloalboreda voicebox-x-cpu` COMPLETE→QUEUED; próximos COMPLETE entre los 16 X RUNNING; GPU (14 QUEUED) sigue sin arrancar pese a cuota 0s quemada.
