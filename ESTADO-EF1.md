# EF1 censo VOICEBOX SOLO KAGGLE — 01:13–01:18 MST Dec 17

Censo rc=0, 75/75 targets (W28+X28+Y4+kmap7+cuota8 cuentas), restantes_exc 0, quota_ok 8/8 (`ef1-censo.log`, `ef1-censo.json`). Adaptado `ee1-censo.py` → `ef1-censo.py` (ee1→ef1/EE1→EF1, ed1→ee1/ED1→EE1 para diff vs EE1, baseline EE), `py_compile` OK rc=0, ejecutado con `timeout -k 15 1500 ~/.venv-kaggle/bin/python ef1-censo.py`, 01:13:21–01:18:17 MST, duración 292.6 s, RONDA 2 targets=0.

Baseline EE: wav894 X15R+13Q+0C W21C+7Q Y fernandocarrerar 3C+gpu QUEUED kmap 7ERROR cuota GPU0/21600 TPU0/72000 8/8 refresh 2026-12-19 docs c784e53.

- W **21C+7Q** sin cambio vs EE. X **15R+13Q+0C** sin cambio vs EE. Y `fernandocarrerar` cpu/cpu2/tpu COMPLETE, gpu QUEUED sin cambio. kmap-gateway-qwen2-5-0-5b **7 ERROR** solo lectura intacto, nunca tocado/cancelado.
- W+X: 21C+15R+20Q. wav 894, diff wav vs EE1 0.
- X RUNNING (15): desintel x-cpu2, x-tpu; descargaintelectual x-cpu, x-tpu; felipeoctavi0 x-cpu, x-cpu2, x-tpu; eduardolicatero x-cpu, x-cpu2; miguelmartinez119 x-cpu, x-cpu2; pabloalboreda x-cpu, x-cpu2; descargaintelectual7 x-cpu2, x-tpu.
- X COMPLETE: 0 en este censo.
- Novedad real vs EE: NO, cero cambios de estado; sin audios nuevos en disco: wav 894.

## Diff vs EE1 (0 cambios; `DIFF_VS_EE1` en ef1-censo.log)

- `DIFF_VS_EE1 []`, `DIFF_CUOTA_VS_EE1 []`, `WAV_DIFF_VS_EE1 0`.
- Sin cambios en W, X, Y, kmap ni cuota.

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

Reserved 0s en 8/8 (GPU y TPU). w/x/y-gpu QUEUED (7+7+1), Kaggle sigue sin ceder GPU. Cero cómputo locales Rubén, solo Kaggle lectura, credenciales solo por ruta (`~/.kaggle/testing-accounts.json`, `~/.kaggle/kaggle.json`) nunca valores, nada en /tmp, sin push Kaggle ni git, sin cancelar nada (kmap intacto).
