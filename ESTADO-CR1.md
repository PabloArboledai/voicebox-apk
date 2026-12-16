# ESTADO-CR1 — Censo VOICEBOX SOLO KAGGLE (cierre 17:45 MST Dec 15)

Censo solo lectura 75 targets (W28 + X28 en 7 cuentas testing + kmap 7
solo lectura + cuota 8 + Y4 fernandocarrerar), `cr1-censo.py` adaptado
de `cq1-censo.py` (cq1→cr1, CQ1→CR1, cp1→cq1/CP1→CQ1 para diff,
baseline_cq actualizado; diff revisado, py_compile rc=0), evidencia
`cr1-censo.log` + `cr1-censo.json`.
Inicio 17:38:14 MST (rc=1: `ModuleNotFoundError: kagglesdk` con python3
del sistema), reintento 17:38:55 MST con `~/.venv-kaggle/bin/python`
ronda 1 targets=75, cortado por timeout de herramienta (180 s) con
40 targets ya guardados en json; resume `CR1_RESUME=1` 17:43:01 MST
ronda 1 targets=35 restantes, ronda 2 targets=0, fin 17:45:28 MST,
**rc=0**, `CENSO_CR1_DONE 144.4 s restantes_exc 0`. Sin tocar nada vivo.

Baseline CQ cierre 17:30 MST Dec 15 (CQ1 17:11): wav840, W21C+7Q,
X8R+19Q+1C, Y fernandocarrerar QUEUED4/4, kmap7ERROR solo lectura
intacto, cuota quemada GPU0s/21600 TPU0s/72000 reserved0 en 8/8
refresh2026-12-19.

## Resumen / novedad real
- **Novedad real: 2 kernels X pasaron QUEUED→RUNNING, sin COMPLETE
  nuevos ni audios nuevos.**
  W **21 COMPLETE + 7 QUEUED** (w-gpu QUEUED 7/7),
  X **10 RUNNING + 17 QUEUED + 1 COMPLETE** (CQ: 8R+19Q+1C),
  Y **QUEUED 4/4**, kmap **7 ERROR** solo lectura intacto,
  wav **840** (`WAV_DIFF_VS_CQ1 0`), quota_ok **8/8**.
- Diff vs CQ1 (`DIFF_VS_CQ1`, 2): `miguelmartinez119 voicebox-x-cpu
  QUEUED→RUNNING`, `miguelmartinez119 voicebox-x-tpu QUEUED→RUNNING`.
  Sin cambios W/Y/kmap. El COMPLETE X sigue siendo pabloalboreda x-cpu
  (ya en CQ, espera de descarga del vigilante según ESTADO-CQ.md).
- 🔥 Cuota quemada **GPU 0s/21600s y TPU 0s/72000s, reserved 0s, en 8/8
  cuentas**, refresh 2026-12-19T00:00:00.000Z; `DIFF_CUOTA_VS_CQ1 []`.
  Saldo intacto: GPU 21600s y TPU 72000s disponibles por cuenta.
  GPU sigue sin ceder (w/x/y-gpu QUEUED); X CPU/TPU corriendo 10R sin
  quemar cuota según API.

## Tabla cuenta / cuota / uso
| Cuenta | GPU quemada/total (reserved) | TPU quemada/total (reserved) | Uso (X RUNNING / Y) |
|---|---|---|---|
| fernandocarrerar | 0s/21600s (0s) | 0s/72000s (0s) | Y y-cpu/cpu2/gpu/tpu QUEUED 4/4 |
| desintel | 0s/21600s (0s) | 0s/72000s (0s) | x-cpu, x-tpu |
| descargaintelectual | 0s/21600s (0s) | 0s/72000s (0s) | x-tpu |
| felipeoctavi0 | 0s/21600s (0s) | 0s/72000s (0s) | x-tpu |
| eduardolicatero | 0s/21600s (0s) | 0s/72000s (0s) | x-cpu, x-tpu |
| miguelmartinez119 | 0s/21600s (0s) | 0s/72000s (0s) | x-cpu, x-tpu (nuevos vs CQ) |
| pabloalboreda | 0s/21600s (0s) | 0s/72000s (0s) | x-tpu; x-cpu COMPLETE (desde CQ) |
| descargaintelectual7 | 0s/21600s (0s) | 0s/72000s (0s) | x-cpu |

W en las 7 testing: w-cpu/w-cpu2/w-tpu COMPLETE, w-gpu QUEUED.
kmap ERROR en las 7 (solo status, nunca tocado/cancelado).
Refresh cuota 2026-12-19T00:00:00.000Z en las 8.

Cero cómputo en locales de Rubén, solo Kaggle, credenciales solo por ruta
(`~/.kaggle/testing-accounts.json`, `~/.kaggle/kaggle.json`; valores nunca
impresos — 0 hits del nombre de campo en json/log), nada en `/tmp`,
sin push/cancel/descarga en CR1, no duplicado vigilante/repush,
sin commit/push a Kaggle ni a GitHub (coordinador).
