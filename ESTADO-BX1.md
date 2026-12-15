# BX1 VOICEBOX SOLO KAGGLE — censo solo lectura (2026-12-15 04:22–04:30 MST, relevo BW)

- Alcance: cero cómputo en locales de Rubén (solo VM de orquestación + Kaggle API), cero push/cancel/descarga/parar nada, kmap intacto solo lectura (nunca tocado ni cancelado), credenciales solo por ruta `~/.kaggle/testing-accounts.json` (nunca impresas/valores). No push (lo hace coordinador BX).
- Método: `bw1-censo.py` adaptado a `bx1-censo.py` por sed (`bw1→bx1`/`BW1→BX1`, luego `bv1→bw1`/`BV1→BW1` para el diff); diff revisado: solo cambian etiqueta BX1, salida `bx1-censo.json`, diff vs `bw1-censo.json`/`diff_vs_bw1`/`DIFF_VS_BW1` y `CENSO_BX1_DONE` — no apunta a sí mismo. `py_compile` OK con `~/.venv-kaggle/bin/python`, concurrencia 10. Corrida única: START 04:22:15 MST, ronda 1 targets=70 (56 W/X + 7 kmap + 7 cuota), ronda 2 retry 7 (kmap ERROR), `CENSO_BX1_DONE 485.3 s`, END 04:30:24 MST rc=0. Lecturas repartidas 04:22–04:30 MST, no foto instantánea. Evidencia: `bx1-censo.log` + `bx1-censo.json` (`diff_vs_bw1` 1 cambio).

## Resultado vs BW (X 0C+9R+19Q, W 21C+7Q, kmap 7 ERROR, cuota 0s/0s refresh 2026-12-19)
| | BW / BW1 | BX1 04:22–04:30 | Δ |
|---|---|---|---|
| W (28) | 21 COMPLETE + 7 QUEUED | **21 COMPLETE + 7 QUEUED** (w-gpu Q7/7) | 0 |
| X (28) | 0 COMPLETE + 9 RUNNING + 19 QUEUED | **0 COMPLETE + 8 RUNNING + 20 QUEUED** | **−1R +1Q** |
| W+X (56) | 21C + 9R + 26Q | **21C + 8R + 27Q** | **−1R +1Q** |
| kmap solo lectura (7) | 7 ERROR | **7 ERROR** | 0 |
| Cuota quemada GPU/TPU | used=0s reserved=0s 7/7, refresh 2026-12-19 | **used=0s reserved=0s 7/7, refresh 2026-12-19** | 0 |

- 🟡 **Novedad real: SÍ (mínima, Kaggle), NO COMPLETE nuevo.** Diff slug a slug vs BW1 (`DIFF_VS_BW1`, 1 cambio, X): descargaintelectual x-cpu RUNNING→QUEUED (consistente con relanzamiento por repush/vigilante entre censos; sin COMPLETE X nuevo en esta foto, sin cambios W, kmap ni cuota).
- Desglose X por tipo BX1: x-cpu 3R+4Q, x-cpu2 2R+5Q, x-gpu 7Q, x-tpu 3R+4Q. Desglose W: w-cpu 7C, w-cpu2 7C, w-gpu 7Q, w-tpu 7C.
- 🔥 **Cuota quemada 7/7: GPU used=0s reserved=0s (total 21600s = 6 h), TPU used=0s reserved=0s (total 72000s = 20 h), refresh 2026-12-19T00:00:00.000Z, quota_ok 7/7.** w-gpu y x-gpu QUEUED en las 7 cuentas: Kaggle sigue sin ceder GPU. TPU tampoco quema pese a w-tpu COMPLETE 7/7 y x-tpu 3R (así lo reporta la API de cuota, igual que en BW1).
- 🟡 kmap: el `ERROR` es status real de sesión devuelto por la API (confirmado en ronda 1 y retry ronda 2 de 7 targets), no fallo de lectura; sigue 7/7 ERROR, persistente. No tocado, no cancelado.

## Tabla por cuenta (BX1, 04:22–04:30 MST)
| cuenta | W cpu/cpu2/gpu/tpu | X cpu/cpu2/gpu/tpu | kmap | GPU used/res | TPU used/res |
|---|---|---|---|---|---|
| desintel | C/C/Q/C | Q/Q/Q/R | ERROR | 0s/0s | 0s/0s |
| descargaintelectual | C/C/Q/C | Q/Q/Q/Q | ERROR | 0s/0s | 0s/0s |
| felipeoctavi0 | C/C/Q/C | Q/R/Q/R | ERROR | 0s/0s | 0s/0s |
| eduardolicatero | C/C/Q/C | R/R/Q/R | ERROR | 0s/0s | 0s/0s |
| miguelmartinez119 | C/C/Q/C | Q/Q/Q/Q | ERROR | 0s/0s | 0s/0s |
| pabloalboreda | C/C/Q/C | R/Q/Q/Q | ERROR | 0s/0s | 0s/0s |
| descargaintelectual7 | C/C/Q/C | R/Q/Q/Q | ERROR | 0s/0s | 0s/0s |

(C=COMPLETE, R=RUNNING, Q=QUEUED. Cuota refresh 2026-12-19 en las 7; GPU total 21600s, TPU total 72000s por cuenta.)

- Evidencia: `bx1-censo.py` (diff vs `bw1-censo.py` solo etiquetas/salida/diff), `bx1-censo.log` (START 04:22:15 MST, RESUMEN_RONDA 1/2, CUOTA/TABLA por cuenta, `DIFF_VS_BW1` 1 cambio, `CENSO_BX1_DONE 485.3 s`, END 04:30:24 MST rc=0), `bx1-censo.json` (`diff_vs_bw1` 1 cambio, quota_ok 7/7, resumen w 21C+7Q / x 8R+20Q).
- Relevo: sin acción BX1 pendiente. 0 COMPLETE X en esta foto; 8 RUNNING X en curso; 20 QUEUED X (7 x-gpu + 13 cpu/cpu2/tpu) esperando cupo; w/x-gpu QUEUED con cuota GPU 0 = GPU sin ceder; kmap 7 ERROR solo lectura seguimiento.
