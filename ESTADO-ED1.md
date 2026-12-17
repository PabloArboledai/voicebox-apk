# ED1 censo VOICEBOX SOLO KAGGLE — 00:32–00:42 MST Dec 17

Censo rc=0, 75/75 targets (W28+X28+Y4+kmap7+cuota8 cuentas), restantes_exc 0, quota_ok 8/8 (`ed1-censo.log`, `ed1-censo.json`). Adaptado `ec1-censo.py` → `ed1-censo.py` (ec1→ed1/EC1→ED1, eb1→ec1/EB1→EC1 para diff, baseline EC), `py_compile` OK rc=0, ejecutado con `timeout -k 15 900 ~/.venv-kaggle/bin/python ed1-censo.py` 00:32:49–00:42:50 MST, duración censo 599.8 s, RONDA 1 targets=75, RONDA 2 targets=0, sin resume.

Baseline EC: wav894 X14R+14Q+0C W21C+7Q Y fernandocarrerar 3C+gpu QUEUED kmap 7ERROR cuota GPU0/21600 TPU0/72000 8/8 refresh 2026-12-19.

- W **21C+7Q** sin cambio vs EC. X **14R+14Q+0C** sin cambio vs EC. Y `fernandocarrerar` cpu/cpu2/tpu COMPLETE, gpu QUEUED sin cambio. kmap-gateway-qwen2-5-0-5b **7 ERROR** solo lectura intacto, nunca tocado/cancelado.
- W+X: 21C+14R+21Q. wav 894, diff wav vs EC1 0.
- X RUNNING (14): desintel x-cpu2, x-tpu; descargaintelectual x-cpu, x-tpu; felipeoctavi0 x-cpu, x-cpu2, x-tpu; eduardolicatero x-cpu, x-cpu2; miguelmartinez119 x-cpu, x-cpu2; pabloalboreda x-cpu2; descargaintelectual7 x-cpu2, x-tpu.
- X COMPLETE: 0 en este censo.
- Novedad real vs EC: NO (sin cambios de estado en Kaggle, sin audios nuevos en disco: wav 894).

## Diff vs EC1 (0 cambios; `DIFF_VS_EC1 []` en ed1-censo.log)

Sin cambios en W, X, Y, kmap. `DIFF_CUOTA_VS_EC1 []`, `WAV_DIFF_VS_EC1 0`.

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
