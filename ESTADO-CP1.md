# ESTADO-CP1 — Censo VOICEBOX SOLO KAGGLE (cierre 16:32 MST Dec 15)

Censo solo lectura 75 targets (W/X 7 cuentas + kmap lectura + cuota 8 +
Y fernandocarrerar), `cp1-censo.py` adaptado de `co1-censo.py`
(sed co1→cp1, CO1→CP1, cn1→co1/CN1→CO1 para diff, baseline CO1;
py_compile rc=0), evidencia `cp1-censo.log` + `cp1-censo.json`.
Intento 1 (16:14 MST aprox.) cortado por timeout de herramienta a los
180 s con 18/75 guardados (`cp1-censo-intento1-timeout.log`,
`cp1-censo-intento1-parcial.json`); reanudado en background con
`env -u PYTHONNOUSERSITE CP1_RESUME=1` 16:18:45 MST, ronda 1 targets=57,
fin 16:32:29 MST, **rc=0**, `CENSO_CP1_DONE 818.7 s restantes_exc 0`,
ronda 2 targets=0. Sin tocar nada vivo.

Baseline CO1 cierre 15:53 MST (CO 16:05): wav840, W21C+7Q, X8R+20Q+0C,
Y fernandocarrerar QUEUED4/4, kmap7ERROR solo lectura intacto,
cuota quemada GPU0s/21600 TPU0s/72000 reserved0 en 8/8 refresh2026-12-19.

## Resumen / novedad real
- **Novedad real: 1 rotación de cola X, sin audios nuevos.**
  W **21 COMPLETE + 7 QUEUED** (w-gpu QUEUED 7/7),
  X **9 RUNNING + 19 QUEUED + 0 COMPLETE** (CO1: 8R+20Q),
  Y **QUEUED 4/4**, kmap **7 ERROR** solo lectura intacto,
  wav **840** (`WAV_DIFF_VS_CO1 0`), quota_ok **8/8**.
- Diff vs CO1 (`DIFF_VS_CO1`, 1): `descargaintelectual voicebox-x-tpu
  QUEUED→RUNNING`. Sin cambios W/Y/kmap.
- 🔥 Cuota quemada **GPU 0s/21600s y TPU 0s/72000s, reserved 0s, en 8/8
  cuentas**, refresh 2026-12-19T00:00:00.000Z; `DIFF_CUOTA_VS_CO1 []`.
  GPU sigue sin ceder (w/x/y-gpu QUEUED); X CPU/TPU corriendo 9R sin quemar
  cuota según API.

## Tabla cuenta / cuota / uso
| Cuenta | GPU usada/total (reserved) | TPU usada/total (reserved) | Uso (X RUNNING / Y) |
|---|---|---|---|
| fernandocarrerar | 0s/21600s (0s) | 0s/72000s (0s) | Y y-cpu/cpu2/gpu/tpu QUEUED 4/4 |
| desintel | 0s/21600s (0s) | 0s/72000s (0s) | x-cpu, x-tpu |
| descargaintelectual | 0s/21600s (0s) | 0s/72000s (0s) | x-tpu (nuevo vs CO1) |
| felipeoctavi0 | 0s/21600s (0s) | 0s/72000s (0s) | x-tpu |
| eduardolicatero | 0s/21600s (0s) | 0s/72000s (0s) | x-cpu, x-tpu |
| miguelmartinez119 | 0s/21600s (0s) | 0s/72000s (0s) | — |
| pabloalboreda | 0s/21600s (0s) | 0s/72000s (0s) | x-cpu, x-tpu |
| descargaintelectual7 | 0s/21600s (0s) | 0s/72000s (0s) | x-cpu |

W en las 7 testing: w-cpu/w-cpu2/w-tpu COMPLETE, w-gpu QUEUED.
kmap ERROR en las 7 (solo status, nunca tocado/cancelado).
Refresh cuota 2026-12-19T00:00:00.000Z en las 8.

Cero cómputo en locales de Rubén, solo Kaggle, credenciales solo por ruta
(`~/.kaggle/testing-accounts.json`, `~/.kaggle/kaggle.json`; valores nunca
impresos — 0 hits del nombre de campo en json/log), nada en `/tmp`,
sin push/cancel/descarga en CP1, no duplicado vigilante/repush,
sin commit/push (coordinador).
