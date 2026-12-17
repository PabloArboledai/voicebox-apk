# EN1 censo VOICEBOX SOLO KAGGLE — cierre 11:22 MST Dec 17

- Censo completo rc=0, 75/75 targets (W28+X28+Y4+kmap7+cuota8), restantes_exc 0, quota_ok 8/8 (`en1-censo.py` adaptado de `em1-censo.py` em1→en1/EM1→EN1, diff repuntado vs em1, `py_compile` rc=0, `en1-censo.json`, `en1-censo.log`, 339.6 s).
- W 21 COMPLETE + 7 QUEUED (w-gpu 7/7 QUEUED); X 14 RUNNING + 14 QUEUED + 0 COMPLETE; Y fernandocarrerar cpu/cpu2/tpu COMPLETE, gpu QUEUED; kmap 7 ERROR solo lectura intacto, nunca tocado/cancelado.
- X RUNNING: desintel x-tpu; descargaintelectual x-cpu/x-cpu2/x-tpu; felipeoctavi0 x-cpu2/x-tpu; eduardolicatero x-cpu/x-cpu2; miguelmartinez119 x-cpu/x-cpu2; pabloalboreda x-cpu/x-tpu; descargaintelectual7 x-cpu2/x-tpu.
- Diff vs EM1: 11 cambios, todos en X (EM X4R+23Q+1C → EN X14R+14Q): RUNNING nuevos desintel x-tpu, descargaintelectual x-cpu2/x-tpu, felipeoctavi0 x-tpu, eduardolicatero x-cpu2, miguelmartinez119 x-cpu/x-cpu2, pabloalboreda x-cpu/x-tpu, descargaintelectual7 x-tpu; eduardolicatero x-tpu COMPLETE→QUEUED por oleada repush (su output ya descargado por vigilante 10:55 MST; marker retirado por oleada repush al re-empujar, markers34). Cuota [] (sin cambios), WAV 894 diff 0.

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

- w/x/y-gpu QUEUED, Kaggle sigue sin ceder GPU. Cero cómputo locales Rubén, credenciales solo por ruta (`~/.kaggle/testing-accounts.json`, `~/.kaggle/kaggle.json`) nunca valores, nada en /tmp.
