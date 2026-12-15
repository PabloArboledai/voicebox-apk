# BW1 VOICEBOX SOLO KAGGLE — censo solo lectura (2026-12-15 03:42–04:00 MST, relevo BV)

- Alcance: cero cómputo en locales de Rubén (solo VM de orquestación + Kaggle API), cero push/cancel/descarga/parar nada, kmap intacto solo lectura (nunca tocado ni cancelado), credenciales solo por ruta `~/.kaggle/testing-accounts.json` (nunca impresas/valores). No push (lo hace coordinador BW).
- Método: `bv1-censo.py` adaptado a `bw1-censo.py` por sed (`bv1→bw1`/`BV1→BW1`, luego `bu1→bv1`/`BU1→BV1` para el diff); diff revisado: solo cambian etiqueta BW1, salida `bw1-censo.json`, diff vs `bv1-censo.json`/`diff_vs_bv1`/`DIFF_VS_BV1` y `CENSO_BW1_DONE` — no apunta a sí mismo. `py_compile` OK con `~/.venv-kaggle/bin/python`, concurrencia 10. Corrida única en background: START 03:42:04 MST, ronda 1 targets=70 (56 W/X + 7 kmap + 7 cuota), ronda 2 retry 7 (kmap ERROR), `CENSO_BW1_DONE 1124.2 s`, END 04:00:53 MST rc=0. Lecturas repartidas 03:42–04:00 MST, no foto instantánea. Evidencia: `bw1-censo.log` + `bw1-censo.json` (`diff_vs_bv1` 3 cambios).

## Resultado vs BV (X 2C+10R+16Q, W 21C+7Q, kmap 7 ERROR, cuota 0s/0s refresh 2026-12-19)
| | BV / BV1 | BW1 03:42–04:00 | Δ |
|---|---|---|---|
| W (28) | 21 COMPLETE + 7 QUEUED | **21 COMPLETE + 7 QUEUED** (w-gpu Q7/7) | 0 |
| X (28) | 2 COMPLETE + 10 RUNNING + 16 QUEUED | **0 COMPLETE + 9 RUNNING + 19 QUEUED** | **−2C −1R +3Q** |
| W+X (56) | 23C + 10R + 23Q | **21C + 9R + 26Q** | **−2C −1R +3Q** |
| kmap solo lectura (7) | 7 ERROR | **7 ERROR** | 0 |
| Cuota quemada GPU/TPU | used=0s reserved=0s 7/7, refresh 2026-12-19 | **used=0s reserved=0s 7/7, refresh 2026-12-19** | 0 |

- 🟡 **Diff slug a slug vs BV1 (`DIFF_VS_BV1`, 3 cambios, todos X, todos a QUEUED):** miguelmartinez119 x-cpu COMPLETE→QUEUED y descargaintelectual7 x-tpu COMPLETE→QUEUED (los 2 COMPLETE X de BV ya no están COMPLETE en esta foto; consistente con relanzamiento por repush/vigilante entre censos), felipeoctavi0 x-cpu RUNNING→QUEUED. Sin COMPLETE X nuevo en esta foto, sin cambios W, kmap ni cuota.
- Desglose X por tipo BW1: x-cpu 4R+3Q, x-cpu2 2R+5Q, x-gpu 7Q, x-tpu 3R+4Q. Desglose W: w-cpu 7C, w-cpu2 7C, w-gpu 7Q, w-tpu 7C.
- 🔥 **Cuota quemada 7/7: GPU used=0s reserved=0s (total 21600s = 6 h), TPU used=0s reserved=0s (total 72000s = 20 h), refresh 2026-12-19T00:00:00.000Z, quota_ok 7/7.** w-gpu y x-gpu QUEUED en las 7 cuentas: Kaggle sigue sin ceder GPU. TPU tampoco quema pese a w-tpu COMPLETE 7/7 y x-tpu 3R (así lo reporta la API de cuota, igual que en BV1).
- 🟡 kmap: el `ERROR` es status real de sesión devuelto por la API (confirmado en ronda 1 y retry ronda 2 de 7 targets), no fallo de lectura; sigue 7/7 ERROR, persistente. No tocado, no cancelado.

## Tabla por cuenta (BW1, 03:42–04:00 MST)
| cuenta | W cpu/cpu2/gpu/tpu | X cpu/cpu2/gpu/tpu | kmap | GPU used/res | TPU used/res |
|---|---|---|---|---|---|
| desintel | C/C/Q/C | Q/Q/Q/R | ERROR | 0s/0s | 0s/0s |
| descargaintelectual | C/C/Q/C | R/Q/Q/Q | ERROR | 0s/0s | 0s/0s |
| felipeoctavi0 | C/C/Q/C | Q/R/Q/R | ERROR | 0s/0s | 0s/0s |
| eduardolicatero | C/C/Q/C | R/R/Q/R | ERROR | 0s/0s | 0s/0s |
| miguelmartinez119 | C/C/Q/C | Q/Q/Q/Q | ERROR | 0s/0s | 0s/0s |
| pabloalboreda | C/C/Q/C | R/Q/Q/Q | ERROR | 0s/0s | 0s/0s |
| descargaintelectual7 | C/C/Q/C | R/Q/Q/Q | ERROR | 0s/0s | 0s/0s |

(C=COMPLETE, R=RUNNING, Q=QUEUED. Cuota refresh 2026-12-19 en las 7; GPU total 21600s, TPU total 72000s por cuenta.)

- Evidencia: `bw1-censo.py` (diff vs `bv1-censo.py` solo etiquetas/salida/diff), `bw1-censo.log` (START 03:42:04 MST, RESUMEN_RONDA 1/2, CUOTA/TABLA por cuenta, `DIFF_VS_BV1` 3 cambios, `CENSO_BW1_DONE 1124.2 s`, END 04:00:53 MST rc=0), `bw1-censo.json` (`diff_vs_bv1` 3 cambios, quota_ok 7/7, resumen w 21C+7Q / x 9R+19Q).
- Relevo: sin acción BW1 pendiente. 0 COMPLETE X en esta foto; 9 RUNNING X en curso; 19 QUEUED X (7 x-gpu + 12 cpu/cpu2/tpu) esperando cupo; w/x-gpu QUEUED con cuota GPU 0 = GPU sin ceder; kmap 7 ERROR solo lectura seguimiento.
