# DZ1 censo VOICEBOX SOLO KAGGLE — 20:21–20:33 MST Dec 16

Censo rc=0, 75/75 targets (W28+X28+Y4+kmap7+cuota8 cuentas), restantes_exc 0, quota_ok 8/8 (`dz1-censo.log`, `dz1-censo.json`). Adaptado `dy1-censo.py` → `dz1-censo.py` (baseline DY cierre 20:00 MST, diff repuntado a `dy1-censo.json`), `py_compile` OK rc=0, ejecutado con `~/.venv-kaggle/bin/python`. Intento 1 cortado por sigterm del runtime a los ~480 s con 30/75 ok (`dz1-censo-intento1.log/.json`); resume `DZ1_RESUME=1` 20:31 MST rehízo 45 targets en 119.8 s, RONDA 2 targets=0, `DZ1_rc=0` 20:33 MST.

- W **21C+7Q** sin cambio. X **1R+27Q+0C** (DY1: 1R+26Q+1C). Y `fernandocarrerar` cpu/cpu2/tpu COMPLETE, gpu QUEUED sin cambio. kmap **7 ERROR** solo lectura intacto, nunca tocado/cancelado.
- Diff vs DY1 (`DIFF_VS_DY1` en dz1-censo.log): 1 cambio X: `descargaintelectual7 voicebox-x-cpu` COMPLETE→QUEUED. `DIFF_CUOTA_VS_DY1 []`, wav 894 diff 0.
- X RUNNING restante (1): desintel x-cpu. X COMPLETE: 0.
- Novedad real vs DY: SÍ cambio de estado en Kaggle (el único X COMPLETE de DY1 volvió a QUEUED: descargaintelectual7 voicebox-x-cpu — compatible con re-push de oleada; este censo solo lectura no lo ejecutó), NO audios nuevos en disco (wav 894).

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

Reserved 0s en 8/8 (GPU y TPU). w/x/y-gpu QUEUED, Kaggle sigue sin ceder GPU. Cero cómputo locales Rubén, solo Kaggle lectura, credenciales solo por ruta (`~/.kaggle/testing-accounts.json`, `~/.kaggle/kaggle.json`) nunca valores, nada en /tmp, sin push Kaggle, sin cancelar nada (kmap intacto).
