# ESTADO-CQ1 — Censo VOICEBOX SOLO KAGGLE (cierre 17:11 MST Dec 15)

Censo solo lectura 75 targets (W/X 7 cuentas + kmap lectura + cuota 8 +
Y fernandocarrerar), `cq1-censo.py` adaptado de `cp1-censo.py`
(sed cp1→cq1, CP1→CQ1, co1→cp1/CO1→CP1 para diff, baseline CP;
py_compile rc=0), evidencia `cq1-censo.log` + `cq1-censo.json`.
Inicio 16:56:10 MST, fin 17:11:41 MST, **rc=0**,
`CENSO_CQ1_DONE 928.5 s restantes_exc 0`, ronda 1 targets=75,
ronda 2 targets=0. Sin tocar nada vivo.

Baseline CP 16:49 MST Dec 15 (cierre CP1 16:32, docs commit b9971f8):
wav840, W21C+7Q, X9R+19Q+0C, Y fernandocarrerar QUEUED4/4,
kmap7ERROR solo lectura intacto,
cuota quemada GPU0s/21600 TPU0s/72000 reserved0 en 8/8 refresh2026-12-19.

## Resumen / novedad real
- **Novedad real: 1 kernel X COMPLETE nuevo, sin audios nuevos aún.**
  W **21 COMPLETE + 7 QUEUED** (w-gpu QUEUED 7/7),
  X **8 RUNNING + 19 QUEUED + 1 COMPLETE** (CP1: 9R+19Q+0C),
  Y **QUEUED 4/4**, kmap **7 ERROR** solo lectura intacto,
  wav **840** (`WAV_DIFF_VS_CP1 0`), quota_ok **8/8**.
- Diff vs CP1 (`DIFF_VS_CP1`, 1): `pabloalboreda voicebox-x-cpu
  RUNNING→COMPLETE`. Sin cambios W/Y/kmap. Ese COMPLETE queda para
  descarga anti-duplicado de CQ2; en CQ1 no se descargó nada.
- 🔥 Cuota quemada **GPU 0s/21600s y TPU 0s/72000s, reserved 0s, en 8/8
  cuentas**, refresh 2026-12-19T00:00:00.000Z; `DIFF_CUOTA_VS_CP1 []`.
  GPU sigue sin ceder (w/x/y-gpu QUEUED); X CPU/TPU corriendo 8R sin quemar
  cuota según API.

## Tabla cuenta / cuota / uso
| Cuenta | GPU quemada/total (reserved) | TPU quemada/total (reserved) | Uso (X RUNNING / Y) |
|---|---|---|---|
| fernandocarrerar | 0s/21600s (0s) | 0s/72000s (0s) | Y y-cpu/cpu2/gpu/tpu QUEUED 4/4 |
| desintel | 0s/21600s (0s) | 0s/72000s (0s) | x-cpu, x-tpu |
| descargaintelectual | 0s/21600s (0s) | 0s/72000s (0s) | x-tpu |
| felipeoctavi0 | 0s/21600s (0s) | 0s/72000s (0s) | x-tpu |
| eduardolicatero | 0s/21600s (0s) | 0s/72000s (0s) | x-cpu, x-tpu |
| miguelmartinez119 | 0s/21600s (0s) | 0s/72000s (0s) | — |
| pabloalboreda | 0s/21600s (0s) | 0s/72000s (0s) | x-tpu; x-cpu COMPLETE (nuevo vs CP1) |
| descargaintelectual7 | 0s/21600s (0s) | 0s/72000s (0s) | x-cpu |

W en las 7 testing: w-cpu/w-cpu2/w-tpu COMPLETE, w-gpu QUEUED.
kmap ERROR en las 7 (solo status, nunca tocado/cancelado).
Refresh cuota 2026-12-19T00:00:00.000Z en las 8.

Cero cómputo en locales de Rubén, solo Kaggle, credenciales solo por ruta
(`~/.kaggle/testing-accounts.json`, `~/.kaggle/kaggle.json`; valores nunca
impresos — 0 hits del nombre de campo en json/log), nada en `/tmp`,
sin push/cancel/descarga en CQ1, no duplicado vigilante/repush
(pid18514/18515 vivos al cierre), sin commit/push directo (coordinador).
