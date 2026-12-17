# EK1 censo VOICEBOX SOLO KAGGLE — cierre 05:40 MST Dec 17

- Censo completo rc=0, 75/75 targets (W28+X28+Y4+kmap7+cuota8), restantes_exc 0, quota_ok 8/8 (`ek1-censo.py` adaptado de `ei1-censo.py` con sed ei1→ek1 / EI1→EK1 y diff repuntado vs ei1, `py_compile` rc=0, `ek1-censo.json`, `ek1-censo.log`, 312.0 s, ts_utc 2026-12-17T12:34:18Z). Intento1 con python3 del sistema rc=1 `ModuleNotFoundError: kagglesdk` sin llamadas a Kaggle (`ek1-censo-intento1-sin-kagglesdk.log`); ejecución válida con `~/.venv-kaggle/bin/python`.
- W 21 COMPLETE + 7 QUEUED (w-gpu 7/7 QUEUED); X 12 RUNNING + 12 QUEUED + 4 COMPLETE; Y fernandocarrerar cpu/cpu2/tpu COMPLETE, gpu QUEUED; kmap 7 ERROR solo lectura intacto, nunca tocado/cancelado.
- Diff vs EI1: kernels 10 cambios, todos en X (EI X20R+8Q+0C → EK X12R+12Q+4C): desintel x-cpu QUEUED→RUNNING, x-tpu RUNNING→COMPLETE; descargaintelectual x-cpu/x-tpu RUNNING→QUEUED; felipeoctavi0 x-cpu2 RUNNING→QUEUED, x-tpu RUNNING→COMPLETE; eduardolicatero x-cpu RUNNING→QUEUED, x-cpu2 RUNNING→COMPLETE; miguelmartinez119 x-cpu2 RUNNING→COMPLETE; descargaintelectual7 x-tpu RUNNING→QUEUED. Cuota [] (sin cambios), WAV 894 diff 0.

| Cuenta | GPU quemada | GPU saldo | TPU quemada | TPU saldo | Refresh |
|---|---|---|---|---|---|
| fernandocarrerar | 0s/21600s reserved 0s | 21600s (6h) | 0s/72000s reserved 0s | 72000s (20h) | 2026-12-19 |
| desintel | 0s/21600s reserved 0s | 21600s (6h) | 0s/72000s reserved 0s | 72000s (20h) | 2026-12-19 |
| descargaintelectual | 0s/21600s reserved 0s | 21600s (6h) | 0s/72000s reserved 0s | 72000s (20h) | 2026-12-19 |
| felipeoctavi0 | 0s/21600s reserved 0s | 21600s (6h) | 0s/72000s reserved 0s | 72000s (20h) | 2026-12-19 |
| eduardolicatero | 0s/21600s reserved 0s | 21600s (6h) | 0s/72000s reserved 0s | 72000s (20h) | 2026-12-19 |
| miguelmartinez119 | 0s/21600s reserved 0s | 21600s (6h) | 0s/72000s reserved 0s | 72000s (20h) | 2026-12-19 |
| pabloalboreda | 0s/21600s reserved 0s | 21600s (6h) | 0s/72000s reserved 0s | 72000s (20h) | 2026-12-19 |
| descargaintelectual7 | 0s/21600s reserved 0s | 21600s (6h) | 0s/72000s reserved 0s | 72000s (20h) | 2026-12-19 |

- w/x/y-gpu QUEUED, Kaggle sigue sin ceder GPU. Cero cómputo locales Rubén, credenciales solo por ruta (`~/.kaggle/testing-accounts.json`, `~/.kaggle/kaggle.json`) nunca valores, nada en /tmp, sin loops vigilante/repush duplicados.
