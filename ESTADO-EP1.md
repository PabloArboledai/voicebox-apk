# EP1 censo VOICEBOX SOLO KAGGLE — cierre 13:07 MST Dec 17

- Censo completo rc=0, 75/75 targets (W28+X28+Y4+kmap7+cuota8), restantes_exc 0, quota_ok 8/8 (`ep1-censo.py` adaptado de `eo1-censo.py` eo1→ep1/EO1→EP1, diff vs eo1, `py_compile` rc=0, `ep1-censo.json`, `ep1-censo.log`, 882.3 s; egress Kaggle lento ~84-139 s/llamada).
- W 21 COMPLETE + 7 QUEUED (w-gpu 7/7 QUEUED); X 16 RUNNING + 12 QUEUED + 0 COMPLETE; Y fernandocarrerar cpu/cpu2/tpu COMPLETE, gpu QUEUED; kmap 7 ERROR solo lectura intacto, nunca tocado/cancelado.
- X RUNNING: desintel x-cpu2/x-tpu; descargaintelectual x-cpu/x-cpu2/x-tpu; felipeoctavi0 x-cpu2/x-tpu; eduardolicatero x-cpu/x-cpu2; miguelmartinez119 x-cpu/x-cpu2; pabloalboreda x-cpu/x-cpu2/x-tpu; descargaintelectual7 x-cpu2/x-tpu.
- Diff vs EO1: 0 cambios (DIFF_VS_EO1 [], DIFF_CUOTA_VS_EO1 [], WAV_DIFF_VS_EO1 0). Sin novedad Kaggle ni audios en EP.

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
