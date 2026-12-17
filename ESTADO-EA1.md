# EA1 censo VOICEBOX SOLO KAGGLE — 23:18–23:23 MST Dec 16

Censo rc=0, 75/75 targets (W28+X28+Y4+kmap7+cuota8 cuentas), restantes_exc 0, quota_ok 8/8 (`ea1-censo.log`, `ea1-censo.json`). Adaptado `dz1-censo.py` → `ea1-censo.py` (sed dz1→ea1, DZ→EA, dy1→dz1/DY→DZ para diff, baseline DZ 23:13 MST Dec 16), `py_compile` OK rc=0, ejecutado con `timeout -k 15 600 ~/.venv-kaggle/bin/python ea1-censo.py` 23:18:46–23:23:53 MST, duración censo 304.9 s, RONDA 2 targets=0, sin resume (restantes_exc 0 en ronda 1).

- W **21C+7Q** sin cambio vs DZ. X **1C+12R+15Q** (DZ: 1R+27Q+0C). Y `fernandocarrerar` cpu/cpu2/tpu COMPLETE, gpu QUEUED sin cambio. kmap-gateway-qwen2-5-0-5b **7 ERROR** solo lectura intacto, nunca tocado/cancelado.
- W+X: 22C+12R+22Q. wav 894, diff wav vs DZ1 0.
- X COMPLETE (1): desintel voicebox-x-cpu (era el único RUNNING de DZ).
- X RUNNING (12): desintel x-cpu2; descargaintelectual x-cpu, x-tpu; felipeoctavi0 x-cpu2, x-tpu; eduardolicatero x-cpu, x-cpu2; miguelmartinez119 x-cpu, x-cpu2; pabloalboreda x-cpu2; descargaintelectual7 x-cpu2, x-tpu.
- Novedad real vs DZ: SÍ, fuerte avance en Kaggle (X 0C+1R → 1C+12R: oleada X arrancó en las 7 cuentas), NO audios nuevos en disco (wav 894).

## Diff vs DZ1 (13 cambios, todos X; `DIFF_VS_DZ1` en ea1-censo.log)

| Cuenta | Kernel | DZ1 → EA1 |
|---|---|---|
| desintel | voicebox-x-cpu | RUNNING → COMPLETE |
| desintel | voicebox-x-cpu2 | QUEUED → RUNNING |
| descargaintelectual | voicebox-x-cpu | QUEUED → RUNNING |
| descargaintelectual | voicebox-x-tpu | QUEUED → RUNNING |
| felipeoctavi0 | voicebox-x-cpu2 | QUEUED → RUNNING |
| felipeoctavi0 | voicebox-x-tpu | QUEUED → RUNNING |
| eduardolicatero | voicebox-x-cpu | QUEUED → RUNNING |
| eduardolicatero | voicebox-x-cpu2 | QUEUED → RUNNING |
| miguelmartinez119 | voicebox-x-cpu | QUEUED → RUNNING |
| miguelmartinez119 | voicebox-x-cpu2 | QUEUED → RUNNING |
| pabloalboreda | voicebox-x-cpu2 | QUEUED → RUNNING |
| descargaintelectual7 | voicebox-x-cpu2 | QUEUED → RUNNING |
| descargaintelectual7 | voicebox-x-tpu | QUEUED → RUNNING |

Sin cambios en W, Y, kmap. `DIFF_CUOTA_VS_DZ1 []`, `WAV_DIFF_VS_DZ1 0`.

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

Reserved 0s en 8/8 (GPU y TPU). w/x/y-gpu QUEUED (7+7+1), Kaggle sigue sin ceder GPU. Cero cómputo locales Rubén, solo Kaggle lectura, credenciales solo por ruta (`~/.kaggle/testing-accounts.json`, `~/.kaggle/kaggle.json`) nunca valores, nada en /tmp, sin push Kaggle, sin cancelar nada (kmap intacto).
