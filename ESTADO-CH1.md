# CH1 censo VOICEBOX SOLO KAGGLE — 10:52 MST Dec 15

**Novedad real: SÍ.** X pasa a **2C+10R+16Q** (CG1: 1C+13R+14Q): 2 COMPLETE nuevos (`desintel/voicebox-x-cpu` y `descargaintelectual/voicebox-x-tpu`, RUNNING→COMPLETE), 1 retroceso COMPLETE→QUEUED (`felipeoctavi0/voicebox-x-tpu`) y 1 retroceso RUNNING→QUEUED (`pabloalboreda/voicebox-x-tpu`). W sigue **21C+7Q**, kmap **7 ERROR** solo lectura intacto (nunca tocado/cancelado), cuota quemada GPU/TPU **0s/0s en 7/7**. Cero cómputo en locales de Rubén, solo lectura Kaggle API desde VM (W28+X28+kmap7+cuota7=70 targets, 7 cuentas), cero push/cancel/descarga, credenciales solo por ruta `~/.kaggle/testing-accounts.json` (valores nunca impresos), nada parado, sin duplicar vigilante/repush, nada en `/tmp`.

- Método: `ch1-censo.py` adaptado de `cg1-censo.py` (diff verificado: solo nombre CH1, salida `ch1-censo.json`, diff vs `cg1-censo.json`/`diff_vs_cg1`/`DIFF_VS_CG1`; solo `get_kernel_session_status` + `get_accelerator_quota_statistics`), `~/.venv-kaggle/bin/python -u ch1-censo.py` en `~/workspace/voicebox-apk`, log `ch1-censo.log`. START **10:34:09 MST** Dec 15, ronda 1 targets=70, ronda 2 retry 7 (kmap ERROR), `CENSO_CH1_DONE 1105.6 s restantes 7`, END **10:52:36 MST rc=0**. Lecturas repartidas 10:34–10:52 MST, no foto instantánea. Evidencia: `ch1-censo.json` + `ch1-censo.log` (rc=0). Vigilante pid7369 / repush pid7554 vivos únicos antes (10:33 MST) y después (10:52 MST), no duplicados.
- Resumen: **W 21 COMPLETE + 7 QUEUED** (w-gpu QUEUED 7/7) · **X 2 COMPLETE + 10 RUNNING + 16 QUEUED** (x-gpu QUEUED 7/7) · W+X 23C+10R+23Q · **kmap 7 ERROR** solo lectura · cuota OK 7/7.
- Cambios individuales vs CG1: **4** (`DIFF_VS_CG1 [["desintel","voicebox-x-cpu","RUNNING","COMPLETE"],["descargaintelectual","voicebox-x-tpu","RUNNING","COMPLETE"],["felipeoctavi0","voicebox-x-tpu","COMPLETE","QUEUED"],["pabloalboreda","voicebox-x-tpu","RUNNING","QUEUED"]]`). COMPLETE nuevos: 2. Retrocesos: 2 (1 desde COMPLETE, 1 desde RUNNING).
- 🔥 Cuota quemada GPU/TPU: **0s/0s en 7/7 cuentas** (GPU 0s/21600s reserved 0s; TPU 0s/72000s reserved 0s), refresh **2026-12-19T00:00:00.000Z** en 7/7. GPU sigue sin ceder: w-gpu y x-gpu QUEUED 14/14 con cuota intacta.

## Tabla por cuenta (W: cpu/cpu2/gpu/tpu · X: cpu/cpu2/gpu/tpu)

| Cuenta | W | X | kmap | Cuota GPU usada/reservada | Cuota TPU usada/reservada | Refresh |
|---|---|---|---|---|---|---|
| desintel | C/C/Q/C | C/R/Q/Q | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| descargaintelectual | C/C/Q/C | R/R/Q/C | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| felipeoctavi0 | C/C/Q/C | R/Q/Q/Q | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| eduardolicatero | C/C/Q/C | Q/Q/Q/Q | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| miguelmartinez119 | C/C/Q/C | R/R/Q/R | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| pabloalboreda | C/C/Q/C | Q/R/Q/Q | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| descargaintelectual7 | C/C/Q/C | Q/R/Q/R | ERROR | 0s/0s | 0s/0s | 2026-12-19 |

C=COMPLETE, R=RUNNING, Q=QUEUED.

## Diff vs CG1

Baseline CG1 09:23 MST Dec 15: wav840, bytes912,947,296, markers31, espera1, W21C+7Q, X1C+13R+14Q, kmap 7ERROR lectura, cuota quemada GPU/TPU 0s/0s 7/7 refresh 2026-12-19, docs bcaecf2.

| Serie | CG1 | CH1 | Cambio |
|---|---|---|---|
| W (28) | 21C+7Q | 21C+7Q | sin cambio, 0 COMPLETE nuevos |
| X (28) | 1C+13R+14Q | 2C+10R+16Q | +1C neto: 2 COMPLETE nuevos (desintel x-cpu, descargaintelectual x-tpu), 1 retroceso C→Q (felipeoctavi0 x-tpu), 1 retroceso R→Q (pabloalboreda x-tpu) |
| kmap (7) | 7 ERROR | 7 ERROR | sin cambio, solo lectura, intacto |
| Cuota GPU/TPU quemada (7) | 0s/0s, refresh 2026-12-19 | 0s/0s, refresh 2026-12-19 | sin cambio |

Relevo: 2 X COMPLETE nuevos listos para descarga anti-duplicado (CH2: desintel x-cpu, descargaintelectual x-tpu); próximos COMPLETE entre los 10 X RUNNING; GPU (14 QUEUED) sigue sin arrancar pese a cuota 0s quemada; vigilante/repush sin duplicar.
