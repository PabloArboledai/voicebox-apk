# CD1 censo VOICEBOX SOLO KAGGLE — 08:07 MST Dec 15

**Novedad: 🟢 X gana 1 COMPLETE.** X pasa de **0C+16R+12Q** (CC) a **1C+16R+11Q** (+1C/0R/−1Q). W sin cambio **21C+7Q**. kmap **7 ERROR** solo lectura, intacto (nunca cancelado/tocado). Cero cómputo en locales de Rubén, solo lectura Kaggle API (W28+X28+kmap7+cuota7=70 targets, 7 cuentas), cero push/cancel/descarga, cero audios, credenciales solo por ruta `~/.kaggle/testing-accounts.json` (valores nunca impresos), nada parado.

- Método: `cd1-censo.py` revisado (adaptado de `cc1-censo.py`: solo cambian nombre, salida `cd1-censo.json` y diff vs `cc1-censo.json`; solo `get_kernel_session_status` + `get_accelerator_quota_statistics`), `~/.venv-kaggle/bin/python -u cd1-censo.py` en `~/workspace/voicebox-apk`. Corrida válida CD1b: START **07:59:36 MST** Dec 15, ronda 1 targets=70, ronda 2 retry 7 (kmap ERROR), `CENSO_CD1_DONE 471.1 s restantes 7`, END **08:07:29 MST rc=0**. Lecturas repartidas 07:59–08:07 MST, no foto instantánea. Evidencia: `cd1-censo.json` + `cd1-censo.log` (rc=0).
- Intentos previos muertos preservados: intento1 parcial (restart daemon, ~62 s, `cd1-censo-intento1-parcial.{json,log}`) e intento2 parcial (timeout del ejecutor, `cd1-censo-intento2-parcial.{json,log}`); ninguno se usó como resultado.
- Resumen: **W 21 COMPLETE + 7 QUEUED** (w-gpu QUEUED 7/7) · **X 1 COMPLETE + 16 RUNNING + 11 QUEUED** (x-gpu QUEUED 7/7) · W+X 22C+16R+18Q · **kmap 7 ERROR** solo lectura · cuota OK 7/7.
- Cambios individuales vs CC (2, únicos): `descargaintelectual voicebox-x-cpu` QUEUED→RUNNING, `descargaintelectual7 voicebox-x-cpu` RUNNING→COMPLETE. W y kmap: 0 cambios. Retrocesos: 0.
- 🔥 Cuota quemada GPU/TPU: **0s/0s en 7/7 cuentas** (GPU 0s/21600s reserved 0s; TPU 0s/72000s reserved 0s), refresh **2026-12-19T00:00:00.000Z** en 7/7. GPU sigue sin ceder: w-gpu y x-gpu QUEUED 14/14 con cuota intacta.

## Tabla por cuenta (W: cpu/cpu2/gpu/tpu · X: cpu/cpu2/gpu/tpu)

| Cuenta | W | X | kmap | Cuota GPU usada/reservada | Cuota TPU usada/reservada | Refresh |
|---|---|---|---|---|---|---|
| desintel | C/C/Q/C | R/R/Q/Q | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| descargaintelectual | C/C/Q/C | R/R/Q/R | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| felipeoctavi0 | C/C/Q/C | R/Q/Q/R | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| eduardolicatero | C/C/Q/C | R/Q/Q/R | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| miguelmartinez119 | C/C/Q/C | R/R/Q/R | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| pabloalboreda | C/C/Q/C | Q/R/Q/R | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| descargaintelectual7 | C/C/Q/C | C/R/Q/R | ERROR | 0s/0s | 0s/0s | 2026-12-19 |

C=COMPLETE, R=RUNNING, Q=QUEUED.

## Diff vs CC

| Serie | CC (X0C+16R+12Q, W21C+7Q, kmap 7ERROR, cuota 0/0) | CD1 | Cambio |
|---|---|---|---|
| W (28) | 21C+7Q | 21C+7Q | sin cambio, 0 COMPLETE nuevos |
| X (28) | 0C+16R+12Q | 1C+16R+11Q | +1C / 0R / −1Q (1 Q→R + 1 R→C) |
| kmap (7) | 7 ERROR | 7 ERROR | sin cambio, solo lectura, intacto |
| Cuota GPU/TPU quemada (7) | 0s/0s, refresh 2026-12-19 | 0s/0s, refresh 2026-12-19 | sin cambio |

Relevo: 1 COMPLETE X nuevo descargable (`descargaintelectual7 voicebox-x-cpu`); próximos COMPLETE entre los 16 X RUNNING; GPU (14 QUEUED) sigue sin arrancar pese a cuota 0s quemada.
