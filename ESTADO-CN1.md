# ESTADO-CN1 — Censo VOICEBOX SOLO KAGGLE (cierre 15:28 MST Dec 15)

Censo 75 targets (W/X 7 cuentas + kmap lectura + cuota 8 + Y fernandocarrerar),
`cn1-censo.py` + resume tras errores DB/daemon/egress (`cn1-censo.log`,
`cn1-censo-resume.log`, `cn1-censo-resume2.log`, `cn1-censo.json`).
`CENSO_CN1_DONE restantes_exc 0`.

## Resumen
- W **21 COMPLETE + 7 QUEUED** (w-gpu QUEUED 7/7), sin cambio vs CM.
- X **8 RUNNING + 20 QUEUED + 0 COMPLETE** (CM1: 2C+5R+21Q; diff 7 cambios de cola,
  oleadas repush consumieron COMPLETE).
- Y fernandocarrerar **QUEUED 4/4** (y-cpu/cpu2/gpu/tpu), igual que push CM4.
- kmap **7 ERROR** solo lectura, intacto, nunca tocado.
- 🔥 Cuota quemada **GPU 0s/21600s y TPU 0s/72000s, reserved 0, en 8/8 cuentas**,
  refresh 2026-12-19T00:00Z; `DIFF_CUOTA_VS_CM3 []`. GPU sigue sin ceder
  (w/x/y-gpu QUEUED); CPU/TPU X corriendo 8R sin quemar cuota según API.

## Tabla cuenta / cuota / uso
| Cuenta | GPU usada/total | TPU usada/total | X RUNNING | Y |
|---|---|---|---|---|
| desintel | 0s/21600s | 0s/72000s | x-tpu | — |
| descargaintelectual | 0s/21600s | 0s/72000s | — | — |
| felipeoctavi0 | 0s/21600s | 0s/72000s | x-cpu2, x-tpu | — |
| eduardolicatero | 0s/21600s | 0s/72000s | x-cpu, x-cpu2, x-tpu | — |
| miguelmartinez119 | 0s/21600s | 0s/72000s | — | — |
| pabloalboreda | 0s/21600s | 0s/72000s | x-cpu | — |
| descargaintelectual7 | 0s/21600s | 0s/72000s | x-cpu | — |
| fernandocarrerar | 0s/21600s | 0s/72000s | — | y-cpu/cpu2/gpu/tpu QUEUED |

W en las 7: w-cpu/w-cpu2/w-tpu COMPLETE, w-gpu QUEUED. kmap ERROR en las 7.
Credenciales solo por ruta, cero locales, nada en /tmp, sin push/cancel/descarga en CN1.
