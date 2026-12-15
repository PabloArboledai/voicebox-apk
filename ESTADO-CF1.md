# CF1 censo VOICEBOX SOLO KAGGLE — 08:50 MST Dec 15

**Novedad real: SÍ.** X pasa a **2C+14R+12Q** (CE: 1C+16R+11Q): 2 COMPLETE nuevos en `eduardolicatero` (`voicebox-x-cpu` y `voicebox-x-tpu`, RUNNING→COMPLETE) y 1 retroceso `descargaintelectual7/voicebox-x-cpu` COMPLETE→QUEUED. W sigue **21C+7Q**, kmap **7 ERROR** solo lectura intacto (nunca tocado/cancelado), cuota quemada GPU/TPU **0s/0s en 7/7**. Cero cómputo en locales de Rubén, solo lectura Kaggle API desde VM (W28+X28+kmap7+cuota7=70 targets, 7 cuentas), cero push/cancel/descarga, credenciales solo por ruta `~/.kaggle/testing-accounts.json` (valores nunca impresos), nada parado, vigilante pid365245 / repush pid365846 únicos vivos sin duplicar (verificados 08:46 y 08:50 MST).

- Método: `cf1-censo.py` adaptado de `ce1-censo.py` (diff: solo nombre CF1, salida `cf1-censo.json`, diff vs `ce1-censo.json`/`diff_vs_ce1`/`DIFF_VS_CE1`; solo `get_kernel_session_status` + `get_accelerator_quota_statistics`), `~/.venv-kaggle/bin/python -u cf1-censo.py` en `~/workspace/voicebox-apk`, log `cf1-censo.log`. START **08:46:17 MST** Dec 15, ronda 1 targets=70, ronda 2 retry 7 (kmap ERROR), `CENSO_CF1_DONE 245.7 s restantes 7`, END **08:50:24 MST rc=0**. Lecturas repartidas 08:46–08:50 MST, no foto instantánea. Evidencia: `cf1-censo.json` + `cf1-censo.log` (rc=0).
- Resumen: **W 21 COMPLETE + 7 QUEUED** (w-gpu QUEUED 7/7) · **X 2 COMPLETE + 14 RUNNING + 12 QUEUED** (x-gpu QUEUED 7/7) · W+X 23C+14R+19Q · **kmap 7 ERROR** solo lectura · cuota OK 7/7.
- Cambios individuales vs CE1/CE: **3** (`DIFF_VS_CE1 [["eduardolicatero","voicebox-x-cpu","RUNNING","COMPLETE"],["eduardolicatero","voicebox-x-tpu","RUNNING","COMPLETE"],["descargaintelectual7","voicebox-x-cpu","COMPLETE","QUEUED"]]`). COMPLETE nuevos: 2. Retrocesos: 1.
- 🔥 Cuota quemada GPU/TPU: **0s/0s en 7/7 cuentas** (GPU 0s/21600s reserved 0s; TPU 0s/72000s reserved 0s), refresh **2026-12-19T00:00:00.000Z** en 7/7. GPU sigue sin ceder: w-gpu y x-gpu QUEUED 14/14 con cuota intacta.

## Tabla por cuenta (W: cpu/cpu2/gpu/tpu · X: cpu/cpu2/gpu/tpu)

| Cuenta | W | X | kmap | Cuota GPU usada/reservada | Cuota TPU usada/reservada | Refresh |
|---|---|---|---|---|---|---|
| desintel | C/C/Q/C | R/R/Q/Q | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| descargaintelectual | C/C/Q/C | R/R/Q/R | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| felipeoctavi0 | C/C/Q/C | R/Q/Q/R | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| eduardolicatero | C/C/Q/C | C/Q/Q/C | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| miguelmartinez119 | C/C/Q/C | R/R/Q/R | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| pabloalboreda | C/C/Q/C | Q/R/Q/R | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| descargaintelectual7 | C/C/Q/C | Q/R/Q/R | ERROR | 0s/0s | 0s/0s | 2026-12-19 |

C=COMPLETE, R=RUNNING, Q=QUEUED.

## Diff vs CE

Baseline CE: wav840, X1C+16R+11Q, W21C+7Q, kmap 7ERROR, cuota quemada GPU/TPU 0s/0s 7/7, docs 9db275d.

| Serie | CE | CF1 | Cambio |
|---|---|---|---|
| W (28) | 21C+7Q | 21C+7Q | sin cambio, 0 COMPLETE nuevos |
| X (28) | 1C+16R+11Q | 2C+14R+12Q | +1C neto: 2 COMPLETE nuevos (eduardolicatero x-cpu/x-tpu), 1 retroceso C→Q (descargaintelectual7 x-cpu) |
| kmap (7) | 7 ERROR | 7 ERROR | sin cambio, solo lectura, intacto |
| Cuota GPU/TPU quemada (7) | 0s/0s, refresh 2026-12-19 | 0s/0s, refresh 2026-12-19 | sin cambio |

Relevo: próximos COMPLETE entre los 14 X RUNNING; 2 X COMPLETE de eduardolicatero listos para descarga anti-duplicado (CF2); GPU (14 QUEUED) sigue sin arrancar pese a cuota 0s quemada; vigilante/repush vivos sin duplicar.
