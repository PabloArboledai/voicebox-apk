# DX1 censo VOICEBOX SOLO KAGGLE — 19:12–19:19 MST Dec 16

Censo rc=0, 75/75 targets (RONDA 1 targets=75, RONDA 2 targets=0), restantes_exc 0, quota_ok 8/8 (`dx1-censo.log`, `dx1-censo.json`, duración 417.6 s). Adaptado `dv1-censo.py` → `dx1-censo.py` (baseline DV, diff repuntado a `dv1-censo.json`), `py_compile` OK rc=0, ejecutado con `~/.venv-kaggle/bin/python`.

- W **21C+7Q** sin cambio. X **3R+25Q+0C** (DV: 4R+22Q+2C). Y `fernandocarrerar` cpu/cpu2/tpu COMPLETE, gpu QUEUED sin cambio. kmap **7 ERROR** solo lectura intacto, nunca tocado/cancelado.
- Diff vs DV1 (`DIFF_VS_DV1` en dx1-censo.log): 3 cambios X, todos →QUEUED: `desintel voicebox-x-tpu` COMPLETE→QUEUED, `felipeoctavi0 voicebox-x-cpu` COMPLETE→QUEUED, `pabloalboreda voicebox-x-cpu` RUNNING→QUEUED. `DIFF_CUOTA_VS_DV1 []`, wav 894 diff 0.
- X RUNNING restantes (3): desintel x-cpu; pabloalboreda x-tpu; descargaintelectual7 x-cpu.
- Novedad real vs DV: SÍ cambio de estado en Kaggle (los 2 X COMPLETE de DV y 1 X RUNNING volvieron a QUEUED — compatible con re-push de oleada entre DV y DX1; este censo solo lectura no lo ejecutó), NO COMPLETE nuevos descargables y NO audios nuevos en disco (wav 894).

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

Reserved 0s en 8/8 (GPU y TPU). w/x/y-gpu QUEUED, Kaggle sigue sin ceder GPU. Cero cómputo locales Rubén, solo Kaggle lectura, credenciales solo por ruta (`~/.kaggle/testing-accounts.json`, `~/.kaggle/kaggle.json`) nunca valores, nada en /tmp, sin push GitHub, loops vigilante/repush no tocados.
