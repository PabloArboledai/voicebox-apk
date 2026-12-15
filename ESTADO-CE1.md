# CE1 censo VOICEBOX SOLO KAGGLE — 08:29 MST Dec 15

**Novedad real: NO.** Sin cambio vs CD en estados ni cuota. X sigue **1C+16R+11Q**, W **21C+7Q**, kmap **7 ERROR** solo lectura intacto (nunca tocado/cancelado), cuota quemada GPU/TPU **0s/0s en 7/7**. Cero cómputo en locales de Rubén, solo lectura Kaggle API (W28+X28+kmap7+cuota7=70 targets, 7 cuentas), cero push/cancel/descarga, credenciales solo por ruta `~/.kaggle/testing-accounts.json` (valores nunca impresos), nada parado, vigilante pid365245 / repush pid365846 vivos sin duplicar (verificados 08:21 y 08:29 MST).

- Método: `ce1-censo.py` adaptado de `cd1-censo.py` (solo cambian nombre, salida `ce1-censo.json` y diff vs `cd1-censo.json`; solo `get_kernel_session_status` + `get_accelerator_quota_statistics`), `~/.venv-kaggle/bin/python -u ce1-censo.py` en `~/workspace/voicebox-apk`, log `ce1-censo.log`. START **08:21:36 MST** Dec 15, ronda 1 targets=70, ronda 2 retry 7 (kmap ERROR), `CENSO_CE1_DONE 455.3 s restantes 7`, END **08:29:15 MST rc=0**. Lecturas repartidas 08:21–08:29 MST, no foto instantánea. Evidencia: `ce1-censo.json` + `ce1-censo.log` (rc=0).
- Resumen: **W 21 COMPLETE + 7 QUEUED** (w-gpu QUEUED 7/7) · **X 1 COMPLETE + 16 RUNNING + 11 QUEUED** (x-gpu QUEUED 7/7) · W+X 22C+16R+18Q · **kmap 7 ERROR** solo lectura · cuota OK 7/7.
- Cambios individuales vs CD1/CD: **0** (`DIFF_VS_CD1 []`). Retrocesos: 0. COMPLETE nuevo: 0.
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

## Diff vs CD

Baseline CD: wav840, X1C+16R+11Q, W21C+7Q, kmap 7ERROR, cuota 0s/0s, docs 70014e8.

| Serie | CD | CE1 | Cambio |
|---|---|---|---|
| W (28) | 21C+7Q | 21C+7Q | sin cambio, 0 COMPLETE nuevos |
| X (28) | 1C+16R+11Q | 1C+16R+11Q | sin cambio, 0 transiciones individuales |
| kmap (7) | 7 ERROR | 7 ERROR | sin cambio, solo lectura, intacto |
| Cuota GPU/TPU quemada (7) | 0s/0s, refresh 2026-12-19 | 0s/0s, refresh 2026-12-19 | sin cambio |

Relevo: próximos COMPLETE entre los 16 X RUNNING; GPU (14 QUEUED) sigue sin arrancar pese a cuota 0s quemada; vigilante/repush vivos sin duplicar.
