# EL1 censo VOICEBOX SOLO KAGGLE — cierre 09:51 MST Dec 17

- Censo completo rc=0, 75/75 targets (W28+X28+Y4+kmap7+cuota8), restantes_exc 0, quota_ok 8/8 (`el1-censo.py` adaptado de `ek1-censo.py` ek1→el1/EK1→EL1, diff repuntado vs ek1, `py_compile` rc=0, `el1-censo.json`, `el1-censo.log`, 400.5 s).
- W 21 COMPLETE + 7 QUEUED (w-gpu 7/7 QUEUED); X 0 RUNNING + 24 QUEUED + 4 COMPLETE; Y fernandocarrerar cpu/cpu2/tpu COMPLETE, gpu QUEUED; kmap 7 ERROR solo lectura intacto, nunca tocado/cancelado.
- Diff vs EK1: kernels 16 cambios, todos en X (EK X12R+12Q+4C → EL X0R+24Q+4C): COMPLETE nuevos desintel/felipeoctavi0/descargaintelectual7 x-cpu y eduardolicatero x-tpu (ya con wav previos); los 4 COMPLETE de EK y resto RUNNING pasaron a QUEUED por oleada repush. Cuota [] (sin cambios), WAV 894 diff 0.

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
