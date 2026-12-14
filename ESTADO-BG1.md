# ESTADO-BG1 VOICEBOX SOLO KAGGLE — censo W/X + cuota quemada + kmap solo lectura (2026-12-14 14:09–14:21 MST)

- Alcance: cero cómputo locales Rubén, solo Kaggle API, cero push/cancel, cero audios no-Kaggle, kmap intacto (solo lectura, no tocado/cancelado), credenciales solo por ruta `~/.kaggle/testing-accounts.json` (nunca impresas), nada parado por BG1. No se tocó `ESTADO-BG.md`.
- Método: `bf1-censo.py` adaptado a `bg1-censo.py` (diff vs `bf1-censo.json`, concurrencia 10, `py_compile` OK con `~/.venv-kaggle/bin/python`). Lanzado 14:09:36 MST, ronda 1 targets=70 (56 W/X + 7 kmap + 7 cuota), ronda 2 retry 6 kmap ERROR, `CENSO_BG1_DONE 703.7 s`, rc=0, fin 14:21:21 MST. Lecturas repartidas 14:09–14:21 MST, no foto instantánea (~75–106 s por llamada). Evidencia `bg1-censo.log` + `bg1-censo.json` (ts_utc 2026-12-14T21:09:37Z).
- Conteo local solo lectura 14:09 y 14:21 MST: wav=624, bytes_wav=684,045,852, RIFF/WAVE 624/624, markers `.descargado`=31, `.part`=0, `.espera-descarga`=0 en `audios/continuo-kaggle/` — idéntico al baseline BF cierre 14:00.

## Resultado vs baseline BF cierre 14:00 MST (BF1 13:18–13:31, BF2 13:18–13:59)
| | Baseline BF cierre 14:00 | BG1 14:09–14:21 | Δ |
|---|---|---|---|
| W (28) | 21 COMPLETE + 7 QUEUED | **21 COMPLETE + 7 QUEUED** (w-gpu Q7/7) | 0 |
| X (28) | 13 RUNNING + 15 QUEUED + 0 COMPLETE | **13 RUNNING + 15 QUEUED + 0 COMPLETE** | 0 |
| W+X (56) | 21C + 13R + 22Q | **21C + 13R + 22Q** | 0 |
| kmap solo lectura (7) | 1 QUEUED + 6 ERROR | **1 QUEUED (desintel) + 6 ERROR** | 0 |
| Cuota quemada GPU/TPU | used=0s reserved=0s 7/7, refresh 2026-12-19 | **used=0s reserved=0s 7/7, refresh 2026-12-19** | 0 |
| wav/bytes/RIFF/markers/.part/.espera | 624 / 684,045,852 / 624 / 31 / 0 / 0 | **624 / 684,045,852 / 624 / 31 / 0 / 0** | 0 |

- 🟠 **Novedad real vs BF: NO.** `DIFF_VS_BF1 []` slug a slug (W/X + kmap + cuota): ningún COMPLETE nuevo, ningún cambio de estado, cuota, kmap ni wav. Los 13 RUNNING X siguen en curso, sin cerrar ninguno entre BF1 y BG1.
- Desglose X por tipo BG1: x-cpu 3R+4Q, x-cpu2 6R+1Q, x-gpu 7Q, x-tpu 4R+3Q+0C. Desglose W: w-cpu 7C, w-cpu2 7C, w-gpu 7Q, w-tpu 7C.
- 🔥 **Cuota quemada 7/7: GPU used=0s reserved=0s (total 21600s = 6 h), TPU used=0s reserved=0s (total 72000s = 20 h), refresh 2026-12-19T00:00:00.000Z, quota_ok 7/7.** w-gpu y x-gpu QUEUED en las 7 cuentas: Kaggle sigue sin ceder T4; la cuota GPU no quema porque nunca arranca. TPU tampoco quema pese a w-tpu COMPLETE 7/7 y x-tpu 4R (así lo reporta la API de cuota, igual que en BF1).
- 🟡 kmap: el `ERROR` es status real de sesión devuelto por la API (confirmado en ronda 1 y retry ronda 2 de 6 targets), no fallo de lectura; persistente en BD1, BE1, BF1 y BG1. Solo desintel QUEUED. No tocado.

## Tabla por cuenta (BG1, 14:09–14:21 MST)
| cuenta | W cpu/cpu2/gpu/tpu | X cpu/cpu2/gpu/tpu | kmap | GPU used/res | TPU used/res |
|---|---|---|---|---|---|
| desintel | C/C/Q/C | R/R/Q/Q | QUEUED | 0s/0s | 0s/0s |
| descargaintelectual | C/C/Q/C | Q/R/Q/R | ERROR | 0s/0s | 0s/0s |
| felipeoctavi0 | C/C/Q/C | R/Q/Q/Q | ERROR | 0s/0s | 0s/0s |
| eduardolicatero | C/C/Q/C | Q/R/Q/Q | ERROR | 0s/0s | 0s/0s |
| miguelmartinez119 | C/C/Q/C | R/R/Q/R | ERROR | 0s/0s | 0s/0s |
| pabloalboreda | C/C/Q/C | Q/R/Q/R | ERROR | 0s/0s | 0s/0s |
| descargaintelectual7 | C/C/Q/C | Q/R/Q/R | ERROR | 0s/0s | 0s/0s |

(C=COMPLETE, R=RUNNING, Q=QUEUED. Cuota refresh 2026-12-19 en las 7. Sin COMPLETE X en BG1.)

- Evidencia: `bg1-censo.py`, `bg1-censo.log` (START 14:09:36 MST, RESUMEN_RONDA 1/2, CUOTA/TABLA por cuenta, `DIFF_VS_BF1 []`, `CENSO_BG1_DONE 703.7 s`, END 14:21:21 MST rc=0), `bg1-censo.json` (`diff_vs_bf1` [], quota_ok 7/7, resumen w 21C+7Q / x 13R+15Q).
- Relevo: sin acción BG1 pendiente. Vigilar (BG2/vigilante): próximos COMPLETE entre los 13 RUNNING X; w/x-gpu QUEUED con cuota GPU 0 = T4 sin ceder; kmap 6 ERROR solo lectura seguimiento.
