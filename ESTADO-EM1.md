# EM1 censo VOICEBOX SOLO KAGGLE — cierre 10:39 MST Dec 17

- Censo completo rc=0, 75/75 targets (W28+X28+Y4+kmap7+cuota8), restantes_exc 0, quota_ok 8/8 (`em1-censo.py` adaptado de `el1-censo.py` el1→em1/EL1→EM1, diff repuntado vs el1, `py_compile` rc=0, `em1-censo.json`, `em1-censo.log`, 955.3 s; ronda1 5 ERROR_EXC transitorios, ronda2 resueltos).
- W 21 COMPLETE + 7 QUEUED (w-gpu 7/7 QUEUED); X 4 RUNNING + 23 QUEUED + 1 COMPLETE (eduardolicatero x-tpu); Y fernandocarrerar cpu/cpu2/tpu COMPLETE, gpu QUEUED; kmap 7 ERROR solo lectura intacto, nunca tocado/cancelado.
- Diff vs EL1: 7 cambios, todos en X (EL X0R+24Q+4C → EM X4R+23Q+1C): RUNNING nuevos descargaintelectual x-cpu, felipeoctavi0 x-cpu2, eduardolicatero x-cpu, descargaintelectual7 x-cpu2; COMPLETE x-cpu de desintel/felipeoctavi0/descargaintelectual7 pasaron a QUEUED por oleada repush. Cuota [] (sin cambios), WAV 894 diff 0.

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
