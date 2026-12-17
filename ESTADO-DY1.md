# DY1 censo VOICEBOX SOLO KAGGLE — 19:46–20:00 MST Dec 16

Censo rc=0, 75/75 targets (RONDA 1 targets=75, RONDA 2 targets=0), restantes_exc 0, quota_ok 8/8 (`dy1-censo.log`, `dy1-censo.json`, duración 810.1 s). Adaptado `dx1-censo.py` → `dy1-censo.py` (baseline DX cierre 19:36 MST, diff repuntado a `dx1-censo.json`), `py_compile` OK rc=0, ejecutado con `~/.venv-kaggle/bin/python`.

- W **21C+7Q** sin cambio. X **1R+26Q+1C** (DX1: 3R+25Q+0C). Y `fernandocarrerar` cpu/cpu2/tpu COMPLETE, gpu QUEUED sin cambio. kmap **7 ERROR** solo lectura intacto, nunca tocado/cancelado.
- Diff vs DX1 (`DIFF_VS_DX1` en dy1-censo.log): 2 cambios X: `pabloalboreda voicebox-x-tpu` RUNNING→QUEUED, `descargaintelectual7 voicebox-x-cpu` RUNNING→COMPLETE. `DIFF_CUOTA_VS_DX1 []`, wav 894 diff 0.
- X RUNNING restante (1): desintel x-cpu. X COMPLETE nuevo (1): descargaintelectual7 x-cpu.
- Novedad real vs DX: SÍ cambio de estado en Kaggle (1 X COMPLETE nuevo descargable: descargaintelectual7 voicebox-x-cpu; 1 X RUNNING volvió a QUEUED: pabloalboreda voicebox-x-tpu — compatible con re-push de oleada; este censo solo lectura no lo ejecutó), NO audios nuevos en disco (wav 894).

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
