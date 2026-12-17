# DV1 censo VOICEBOX SOLO KAGGLE — 17:51–18:00 MST Dec 16

Censo rc=0, 75/75 targets, restantes_exc 0, quota_ok 8/8 (`dv1-censo.log`, `dv1-censo.json`, duración 539.0 s). Adaptado `du1-censo.py` → `dv1-censo.py` (diff repuntado a `du1-censo.json`), `py_compile` OK, ejecutado con `~/.venv-kaggle/bin/python` (intento1 con python3 del sistema rc=1 `ModuleNotFoundError: kagglesdk`, sin llamadas a Kaggle, guardado en `dv1-censo-intento1-sin-kagglesdk.log`).

- W **21C+7Q** sin cambio. X **4R+22Q+2C** (DU1: 6R+22Q+0C). Y `fernandocarrerar` cpu/cpu2/tpu COMPLETE, gpu QUEUED. kmap **7 ERROR** solo lectura intacto, nunca tocado/cancelado.
- Diff vs DU1: 2 cambios X, ambos RUNNING→COMPLETE: `desintel voicebox-x-tpu`, `felipeoctavi0 voicebox-x-cpu` (ver `DIFF_VS_DU1` en dv1-censo.log). `DIFF_CUOTA_VS_DU1 []`, wav 894 diff 0.
- X RUNNING restantes (4): desintel x-cpu; pabloalboreda x-cpu/x-tpu; descargaintelectual7 x-cpu.
- Novedad real: SÍ en Kaggle (2 X COMPLETE nuevos, descargables por DV2), NO audios nuevos en disco todavía (wav 894).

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
