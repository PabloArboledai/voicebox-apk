# CG1 censo VOICEBOX SOLO KAGGLE — 09:23 MST Dec 15

**Novedad real: SÍ.** X pasa a **1C+13R+14Q** (CF: 2C+14R+12Q): 1 COMPLETE nuevo en `felipeoctavi0/voicebox-x-tpu` (RUNNING→COMPLETE) y 2 retrocesos `eduardolicatero` (`voicebox-x-cpu` y `voicebox-x-tpu`, COMPLETE→QUEUED). W sigue **21C+7Q**, kmap **7 ERROR** solo lectura intacto (nunca tocado/cancelado), cuota quemada GPU/TPU **0s/0s en 7/7**. Cero cómputo en locales de Rubén, solo lectura Kaggle API desde VM (W28+X28+kmap7+cuota7=70 targets, 7 cuentas), cero push/cancel/descarga, credenciales solo por ruta `~/.kaggle/testing-accounts.json` (valores nunca impresos), nada parado, sin duplicar vigilante/repush, nada en `/tmp`.

- Método: `cg1-censo.py` adaptado de `cf1-censo.py` (diff: solo nombre CG1, salida `cg1-censo.json`, diff vs `cf1-censo.json`/`diff_vs_cf1`/`DIFF_VS_CF1`; solo `get_kernel_session_status` + `get_accelerator_quota_statistics`), `~/.venv-kaggle/bin/python -u cg1-censo.py` en `~/workspace/voicebox-apk`, log `cg1-censo.log`. START **09:16:27 MST** Dec 15, ronda 1 targets=70, ronda 2 retry 7 (kmap ERROR), `CENSO_CG1_DONE 396.8 s restantes 7`, END **09:23:10 MST rc=0**. Lecturas repartidas 09:16–09:23 MST, no foto instantánea. Evidencia: `cg1-censo.json` + `cg1-censo.log` (rc=0).
- Resumen: **W 21 COMPLETE + 7 QUEUED** (w-gpu QUEUED 7/7) · **X 1 COMPLETE + 13 RUNNING + 14 QUEUED** (x-gpu QUEUED 7/7) · W+X 22C+13R+21Q · **kmap 7 ERROR** solo lectura · cuota OK 7/7.
- Cambios individuales vs CF1/CF: **3** (`DIFF_VS_CF1 [["felipeoctavi0","voicebox-x-tpu","RUNNING","COMPLETE"],["eduardolicatero","voicebox-x-cpu","COMPLETE","QUEUED"],["eduardolicatero","voicebox-x-tpu","COMPLETE","QUEUED"]]`). COMPLETE nuevos: 1. Retrocesos: 2.
- 🔥 Cuota quemada GPU/TPU: **0s/0s en 7/7 cuentas** (GPU 0s/21600s reserved 0s; TPU 0s/72000s reserved 0s), refresh **2026-12-19T00:00:00.000Z** en 7/7. GPU sigue sin ceder: w-gpu y x-gpu QUEUED 14/14 con cuota intacta.

## Tabla por cuenta (W: cpu/cpu2/gpu/tpu · X: cpu/cpu2/gpu/tpu)

| Cuenta | W | X | kmap | Cuota GPU usada/reservada | Cuota TPU usada/reservada | Refresh |
|---|---|---|---|---|---|---|
| desintel | C/C/Q/C | R/R/Q/Q | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| descargaintelectual | C/C/Q/C | R/R/Q/R | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| felipeoctavi0 | C/C/Q/C | R/Q/Q/C | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| eduardolicatero | C/C/Q/C | Q/Q/Q/Q | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| miguelmartinez119 | C/C/Q/C | R/R/Q/R | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| pabloalboreda | C/C/Q/C | Q/R/Q/R | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| descargaintelectual7 | C/C/Q/C | Q/R/Q/R | ERROR | 0s/0s | 0s/0s | 2026-12-19 |

C=COMPLETE, R=RUNNING, Q=QUEUED.

## Diff vs CF

Baseline CF 09:08 MST Dec 15: wav840, X2C+14R+12Q, W21C+7Q, kmap 7ERROR lectura, cuota quemada GPU/TPU 0s/0s 7/7 refresh 2026-12-19, docs bcaecf2.

| Serie | CF | CG1 | Cambio |
|---|---|---|---|
| W (28) | 21C+7Q | 21C+7Q | sin cambio, 0 COMPLETE nuevos |
| X (28) | 2C+14R+12Q | 1C+13R+14Q | −1C neto: 1 COMPLETE nuevo (felipeoctavi0 x-tpu), 2 retrocesos C→Q (eduardolicatero x-cpu/x-tpu) |
| kmap (7) | 7 ERROR | 7 ERROR | sin cambio, solo lectura, intacto |
| Cuota GPU/TPU quemada (7) | 0s/0s, refresh 2026-12-19 | 0s/0s, refresh 2026-12-19 | sin cambio |

Relevo: próximos COMPLETE entre los 13 X RUNNING; 1 X COMPLETE de felipeoctavi0 listo para descarga anti-duplicado (CG2); GPU (14 QUEUED) sigue sin arrancar pese a cuota 0s quemada; vigilante/repush sin duplicar.
