# EE1 censo VOICEBOX SOLO KAGGLE — 00:53–01:05 MST Dec 17

Censo rc=0, 75/75 targets (W28+X28+Y4+kmap7+cuota8 cuentas), restantes_exc 0, quota_ok 8/8 (`ee1-censo.log`, `ee1-censo.json`). Adaptado `ed1-censo.py` → `ee1-censo.py` (ed1→ee1/ED1→EE1, ec1→ed1/EC1→ED1 para diff vs ED1, baseline ED), `py_compile` OK rc=0, ejecutado con `timeout -k 15 1500 ~/.venv-kaggle/bin/python ee1-censo.py`. Primera corrida 00:53:37 MST cortada por el runtime tras 20/75 targets (respaldo `ee1-censo-intento1.log/.json`); reanudada con `EE1_RESUME=1` (55 targets restantes, sin repetir los OK), tramo final 01:00:17–01:05:54 MST, duración tramo final 336.3 s, RONDA 2 targets=0.

Baseline ED: wav894 X14R+14Q+0C W21C+7Q Y fernandocarrerar 3C+gpu QUEUED kmap 7ERROR cuota GPU0/21600 TPU0/72000 8/8 refresh 2026-12-19.

- W **21C+7Q** sin cambio vs ED. X **15R+13Q+0C** (vs ED 14R+14Q+0C). Y `fernandocarrerar` cpu/cpu2/tpu COMPLETE, gpu QUEUED sin cambio. kmap-gateway-qwen2-5-0-5b **7 ERROR** solo lectura intacto, nunca tocado/cancelado.
- W+X: 21C+15R+20Q. wav 894, diff wav vs ED1 0.
- X RUNNING (15): desintel x-cpu2, x-tpu; descargaintelectual x-cpu, x-tpu; felipeoctavi0 x-cpu, x-cpu2, x-tpu; eduardolicatero x-cpu, x-cpu2; miguelmartinez119 x-cpu, x-cpu2; pabloalboreda x-cpu, x-cpu2; descargaintelectual7 x-cpu2, x-tpu.
- X COMPLETE: 0 en este censo.
- Novedad real vs ED: SÍ, 1 cambio de estado (ver diff); sin audios nuevos en disco: wav 894.

## Diff vs ED1 (1 cambio; `DIFF_VS_ED1` en ee1-censo.log)

- `pabloalboreda` `voicebox-x-cpu`: QUEUED → RUNNING.
- Sin cambios en W, Y, kmap ni resto de X. `DIFF_CUOTA_VS_ED1 []`, `WAV_DIFF_VS_ED1 0`.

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
