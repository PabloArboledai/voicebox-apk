# ESTADO-CO1 — Censo VOICEBOX SOLO KAGGLE (cierre 15:53 MST Dec 15)

Censo solo lectura 75 targets (W/X 7 cuentas + kmap lectura + cuota 8 +
Y fernandocarrerar), `co1-censo.py` adaptado de `cn1-censo.py`
(diff vs `cn1-censo.json`), evidencia `co1-censo.log` + `co1-censo.json`.
Inicio 15:38:40 MST, fin 15:53:02 MST, **rc=0**,
`CENSO_CO1_DONE 858.7 s restantes_exc 0`. Ronda 1: 63/75 ok,
12 `ERROR_EXC` (egress, desintel casi todo); ronda 2 (12 targets) cerró 0
restantes. Intento previo 15:37 MST rc=1 `ModuleNotFoundError: kagglesdk`
por `PYTHONNOUSERSITE=1` del entorno (`co1-censo-intento1.log`); relanzado
con `env -u PYTHONNOUSERSITE`, sin tocar nada vivo.

Baseline CN cierre 15:29 MST: wav840, W21C+7Q, X8R+20Q,
Y fernandocarrerar QUEUED4/4, kmap7ERROR solo lectura intacto,
cuota quemada GPU0s/21600 TPU0s/72000 en 8/8 refresh2026-12-19,
docs12a46bc recibo.

## Resumen / novedad real
- **Novedad real: solo rotación de cola X (4 cambios), sin audios nuevos.**
  Totales idénticos a CN1: W **21 COMPLETE + 7 QUEUED** (w-gpu QUEUED 7/7),
  X **8 RUNNING + 20 QUEUED + 0 COMPLETE**, Y **QUEUED 4/4**,
  kmap **7 ERROR** solo lectura intacto, wav **840** (`WAV_DIFF_VS_CN1 0`).
- Diff vs CN1 (`DIFF_VS_CN1`, 4): `desintel voicebox-x-cpu QUEUED→RUNNING`,
  `felipeoctavi0 voicebox-x-cpu2 RUNNING→QUEUED`,
  `eduardolicatero voicebox-x-cpu2 RUNNING→QUEUED`,
  `pabloalboreda voicebox-x-tpu QUEUED→RUNNING`. Sin cambios W/Y/kmap.
- 🔥 Cuota quemada **GPU 0s/21600s y TPU 0s/72000s, reserved 0s, en 8/8
  cuentas**, refresh 2026-12-19T00:00:00.000Z; `DIFF_CUOTA_VS_CN1 []`.
  GPU sigue sin ceder (w/x/y-gpu QUEUED); X CPU/TPU corriendo 8R sin quemar
  cuota según API.

## Tabla cuenta / cuota / uso
| Cuenta | GPU usada/total (reserved) | TPU usada/total (reserved) | Uso (X RUNNING / Y) |
|---|---|---|---|
| fernandocarrerar | 0s/21600s (0s) | 0s/72000s (0s) | Y y-cpu/cpu2/gpu/tpu QUEUED 4/4 |
| desintel | 0s/21600s (0s) | 0s/72000s (0s) | x-cpu, x-tpu |
| descargaintelectual | 0s/21600s (0s) | 0s/72000s (0s) | — |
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
impresos — `kgat` solo como nombre de campo en el script heredado, 0 hits
en json/log), nada en `/tmp`, sin push/cancel/descarga en CO1, no duplicado
vigilante/repush, sin commit/push (coordinador).
