# DU1 censo VOICEBOX SOLO KAGGLE — 17:20–17:30 MST Dec 16

Censo rc=0, 75/75 targets, restantes_exc 0, quota_ok 8/8 (`du1-censo.log`, `du1-censo.json`, duración 591.5 s).

- W **21C+7Q** sin cambio. X **6R+22Q+0C** (DT1: 6R+11Q+11C; los 11 COMPLETE de DT1 volvieron a QUEUED, re-encolados por la oleada/repush; los 6 RUNNING siguen RUNNING). Y `fernandocarrerar` cpu/cpu2/tpu COMPLETE, gpu QUEUED. kmap **7 ERROR** solo lectura intacto, nunca tocado.
- Diff vs DT1: 11 cambios X, todos COMPLETE→QUEUED (desintel x-cpu2; descargaintelectual x-cpu/x-cpu2/x-tpu; eduardolicatero x-cpu2; miguelmartinez119 x-cpu/x-cpu2/x-tpu; pabloalboreda x-cpu2; descargaintelectual7 x-cpu2/x-tpu; ver `DIFF_VS_DT1` en du1-censo.log). `DIFF_CUOTA_VS_DT1 []`, wav 894 diff 0.
- Novedad real: SÍ en Kaggle (X 11C→0C / 11Q→22Q), NO audios nuevos (wav 894).

## Tabla cuota 8 cuentas

| Cuenta | GPU quemada/total | TPU quemada/total | Saldo | Refresh |
|---|---|---|---|---|
| fernandocarrerar | 0s/21600s | 0s/72000s | GPU 6h + TPU 20h | 2026-12-19 |
| desintel | 0s/21600s | 0s/72000s | GPU 6h + TPU 20h | 2026-12-19 |
| descargaintelectual | 0s/21600s | 0s/72000s | GPU 6h + TPU 20h | 2026-12-19 |
| felipeoctavi0 | 0s/21600s | 0s/72000s | GPU 6h + TPU 20h | 2026-12-19 |
| eduardolicatero | 0s/21600s | 0s/72000s | GPU 6h + TPU 20h | 2026-12-19 |
| miguelmartinez119 | 0s/21600s | 0s/72000s | GPU 6h + TPU 20h | 2026-12-19 |
| pabloalboreda | 0s/21600s | 0s/72000s | GPU 6h + TPU 20h | 2026-12-19 |
| descargaintelectual7 | 0s/21600s | 0s/72000s | GPU 6h + TPU 20h | 2026-12-19 |

Reserved 0 en 8/8. w/x/y-gpu QUEUED, Kaggle sigue sin ceder GPU. Cero cómputo locales Rubén, solo Kaggle, credenciales por ruta nunca valores, nada en /tmp.
