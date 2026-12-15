# CC1 censo VOICEBOX SOLO KAGGLE — 07:29 MST Dec 15

**Novedad: 🟡 X pierde sus 3 COMPLETE (COMPLETE→QUEUED, compatible con relanzamiento de oleada entre censos; el censo solo lectura no lo confirma).** X pasa de **3C+16R+9Q** (CB) a **0C+16R+12Q** (−3C/0R/+3Q). W sin cambio **21C+7Q**. kmap **7 ERROR** solo lectura, intacto (nunca cancelado/tocado). Cero cómputo en locales de Rubén, solo lectura Kaggle API (W/X+kmap+cuota, 7 cuentas, 70 targets), cero push/cancel/descarga, cero audios, credenciales solo por ruta `~/.kaggle/testing-accounts.json` (valores nunca impresos), nada parado.

- Método: `cc1-censo.py` adaptado de `cb1-censo.py` (diff vs `cb1-censo.json`), `~/.venv-kaggle/bin/python -u cc1-censo.py` en `~/workspace/voicebox-apk`. Corrida válida: START **07:24:16 MST** Dec 15, ronda 1 targets=70 (W28+X28+kmap7+cuota7), ronda 2 retry 7 (kmap ERROR), `CENSO_CC1_DONE 273.1 s restantes 7`, END **07:28:54 MST rc=0**. Lecturas repartidas 07:24–07:29 MST, no foto instantánea. Evidencia: `cc1-censo.json` + `cc1-censo.log` (RC=0).
- Intento 1 (07:18:14 MST) cortado por timeout del ejecutor en ronda 2; su ronda 1 completa (70 targets) dio los mismos conteos W21C+7Q, X16R+12Q, kmap 7ERROR, cuota 7/7 OK (`cc1-censo-intento1.json` / `cc1-censo-intento1-timeout.log`), corroborando la corrida válida.
- Resumen: **W 21 COMPLETE + 7 QUEUED** (w-gpu QUEUED 7/7) · **X 0 COMPLETE + 16 RUNNING + 12 QUEUED** (x-gpu QUEUED 7/7) · W+X 21C+16R+19Q · **kmap 7 ERROR** solo lectura · cuota OK 7/7.
- 🟡 Retrocesos vs CB (3, todos X, únicos cambios individuales): `desintel voicebox-x-tpu` COMPLETE→QUEUED, `felipeoctavi0 voicebox-x-cpu2` COMPLETE→QUEUED, `eduardolicatero voicebox-x-cpu2` COMPLETE→QUEUED. COMPLETE nuevos: 0. W y kmap: 0 cambios.
- 🔥 Cuota quemada GPU/TPU: **0s/0s en 7/7 cuentas** (GPU 0s/21600s reserved 0s; TPU 0s/72000s reserved 0s), refresh **2026-12-19T00:00:00.000Z** en 7/7. GPU sigue sin ceder: w-gpu y x-gpu QUEUED 14/14 con cuota intacta.

## Tabla por cuenta (W: cpu/cpu2/gpu/tpu · X: cpu/cpu2/gpu/tpu)

| Cuenta | W | X | kmap | Cuota GPU usada/reservada | Cuota TPU usada/reservada | Refresh |
|---|---|---|---|---|---|---|
| desintel | C/C/Q/C | R/R/Q/Q | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| descargaintelectual | C/C/Q/C | Q/R/Q/R | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| felipeoctavi0 | C/C/Q/C | R/Q/Q/R | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| eduardolicatero | C/C/Q/C | R/Q/Q/R | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| miguelmartinez119 | C/C/Q/C | R/R/Q/R | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| pabloalboreda | C/C/Q/C | Q/R/Q/R | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| descargaintelectual7 | C/C/Q/C | R/R/Q/R | ERROR | 0s/0s | 0s/0s | 2026-12-19 |

C=COMPLETE, R=RUNNING, Q=QUEUED.

## Diff vs CB

| Serie | CB (X3C+16R+9Q, W21C+7Q, kmap 7ERROR, cuota 0/0) | CC1 | Cambio |
|---|---|---|---|
| W (28) | 21C+7Q | 21C+7Q | sin cambio, 0 COMPLETE nuevos |
| X (28) | 3C+16R+9Q | 0C+16R+12Q | −3C (3 retrocesos C→Q) / 0R / +3Q |
| kmap (7) | 7 ERROR | 7 ERROR | sin cambio, solo lectura, intacto |
| Cuota GPU/TPU quemada (7) | 0s/0s, refresh 2026-12-19 | 0s/0s, refresh 2026-12-19 | sin cambio |

Relevo: sin COMPLETE X que descargar en este censo (los 3 de CB ya figuran QUEUED); próximos COMPLETE entre los 16 X RUNNING; GPU (14 QUEUED) sigue sin arrancar pese a cuota 0s quemada.
