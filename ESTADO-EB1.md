# EB1 censo VOICEBOX SOLO KAGGLE — 23:48–23:56 MST Dec 16

Censo rc=0, 75/75 targets (W28+X28+Y4+kmap7+cuota8 cuentas), restantes_exc 0, quota_ok 8/8 (`eb1-censo.log`, `eb1-censo.json`). Adaptado `ea1-censo.py` → `eb1-censo.py` (ea1→eb1/EA1→EB1, dz1→ea1/DZ1→EA1 para diff, baseline EA 23:44 MST Dec 16), `py_compile` OK rc=0, ejecutado con `timeout -k 15 600 ~/.venv-kaggle/bin/python eb1-censo.py` 23:48:08–23:56:55 MST, duración censo 527.0 s, RONDA 1 targets=75, RONDA 2 targets=0, sin resume.

- W **21C+7Q** sin cambio vs EA. X **14R+14Q+0C** (EA: 12R+15Q+1C). Y `fernandocarrerar` cpu/cpu2/tpu COMPLETE, gpu QUEUED sin cambio. kmap-gateway-qwen2-5-0-5b **7 ERROR** solo lectura intacto, nunca tocado/cancelado.
- W+X: 21C+14R+21Q. wav 894, diff wav vs EA1 0.
- X RUNNING (14): desintel x-cpu2, x-tpu; descargaintelectual x-cpu, x-tpu; felipeoctavi0 x-cpu, x-cpu2, x-tpu; eduardolicatero x-cpu, x-cpu2; miguelmartinez119 x-cpu, x-cpu2; pabloalboreda x-cpu2; descargaintelectual7 x-cpu2, x-tpu.
- X COMPLETE: 0 en este censo (el único COMPLETE de EA, desintel x-cpu, ahora figura QUEUED: sesión nueva en cola observada, no tocada por este censo).
- Novedad real vs EA: SÍ en Kaggle (X 12R→14R, +2 QUEUED→RUNNING y 1 COMPLETE→QUEUED), NO audios nuevos en disco (wav 894).

## Diff vs EA1 (3 cambios, todos X; `DIFF_VS_EA1` en eb1-censo.log)

| Cuenta | Kernel | EA1 → EB1 |
|---|---|---|
| desintel | voicebox-x-cpu | COMPLETE → QUEUED |
| desintel | voicebox-x-tpu | QUEUED → RUNNING |
| felipeoctavi0 | voicebox-x-cpu | QUEUED → RUNNING |

Sin cambios en W, Y, kmap. `DIFF_CUOTA_VS_EA1 []`, `WAV_DIFF_VS_EA1 0`.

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

Reserved 0s en 8/8 (GPU y TPU). w/x/y-gpu QUEUED (7+7+1), Kaggle sigue sin ceder GPU. Cero cómputo locales Rubén, solo Kaggle lectura, credenciales solo por ruta (`~/.kaggle/testing-accounts.json`, `~/.kaggle/kaggle.json`) nunca valores, nada en /tmp, sin push Kaggle, sin cancelar nada (kmap intacto), sin duplicar loops vigilante/repush.
