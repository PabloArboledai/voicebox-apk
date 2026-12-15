# BM1 VOICEBOX SOLO KAGGLE — censo solo lectura (2026-12-14 18:37–18:54 MST)

- Alcance: cero cómputo en locales de Rubén (solo VM de orquestación + Kaggle API), cero audios no-Kaggle, cero push/cancel/descarga/parar nada, kmap intacto solo lectura (no cancelado), credenciales solo por ruta `~/.kaggle/testing-accounts.json` (nunca impresas/valores).
- Método: `bl1-censo.py` adaptado a `bm1-censo.py` (diff vs `bl1-censo.json`, concurrencia 10, `py_compile` OK con `~/.venv-kaggle/bin/python`). START 18:37:47 MST, ronda 1 targets=70 (56 W/X + 7 kmap + 7 cuota), ronda 2 retry 6 kmap ERROR, `CENSO_BM1_DONE 1009.8 s`, END 18:54:38 MST rc=0. Lecturas repartidas 18:37–18:54 MST, no foto instantánea. Evidencia: `bm1-censo.log` + `bm1-censo.json` (ts_utc 2026-12-15T01:37:48Z). Nota: la clave JSON heredada por sed `diff_vs_bk1` se renombró a `diff_vs_bl1` 18:54 MST sin tocar valores (el log ya decía `DIFF_VS_BL1`).
- Vigilante/repush únicos vivos (verificado 18:37:37 y 18:54:41 MST, `pgrep -af` exacto + `ps`): vigilante `2528 python3 x-kaggle-vigilante.py` (1, elapsed 01:50:17 al cierre), repush `2533 bash x-repush-loop.sh` (1, elapsed 01:50:17). Mismos pid que baseline BL cierre 18:27; sin duplicados, nada parado por BM1.
- Conteo local solo lectura en `audios/continuo-kaggle/`:
  - ANTES 18:37:40 MST: wav=840, bytes=912,947,296, RIFF/WAVE 840/840, cero 0B, markers `.descargado`=31, `.part`=0, `.espera-descarga`=0.
  - DESPUÉS 18:54:41 MST: wav=840, bytes=912,947,296, RIFF/WAVE 840/840, cero 0B, markers=31, `.part`=0, `.espera-descarga`=0. Sin cambio durante la ventana; BM1 no descargó nada.

## Resultado vs baseline BL cierre 18:27 MST
| | Baseline BL cierre 18:27 | BM1 18:37–18:54 | Δ |
|---|---|---|---|
| W (28) | 21 COMPLETE + 7 QUEUED | **21 COMPLETE + 7 QUEUED** (w-gpu Q7/7) | 0 |
| X (28) | 13 RUNNING + 15 QUEUED + 0 COMPLETE | **14 RUNNING + 14 QUEUED + 0 COMPLETE** | +1R, −1Q, 0C |
| W+X (56) | 21C + 13R + 22Q | **21C + 14R + 21Q** | +1R, −1Q |
| kmap solo lectura (7) | 1 QUEUED + 6 ERROR | **1 QUEUED (desintel) + 6 ERROR** | 0 |
| Cuota quemada GPU/TPU | used=0s reserved=0s 7/7, refresh 2026-12-19 | **used=0s reserved=0s 7/7, refresh 2026-12-19** | 0 |
| wav/bytes/RIFF/markers/.part | 840 / 912,947,296 / 840/840 / 31 / 0 | **840 / 912,947,296 / 840/840 / 31 / 0** | 0 |
| vigilante/repush | pid2528 / pid2533 únicos | **pid2528 / pid2533 únicos** | 0 |

- 🟡 **Novedad real vs BL cierre: SÍ, mínima (sin COMPLETE ni wav nuevo).** Único cambio slug a slug vs barrido 3 de BL2 (18:22–18:26 MST, `bl2-download-3.json`, X13R+15Q+0C): **pabloalboreda voicebox-x-tpu QUEUED→RUNNING**. Sin cambios W, kmap, cuota ni audios.
- Diff vs censo BL1 (17:53–18:04 MST, X12R+15Q+1C), 3 cambios (`DIFF_VS_BL1`): desintel voicebox-x-cpu2 COMPLETE→QUEUED (oleada repush ya conocida en BL), descargaintelectual voicebox-x-tpu QUEUED→RUNNING (ya RUNNING en barrido 3 BL2 18:25 MST), pabloalboreda voicebox-x-tpu QUEUED→RUNNING (el único posterior al cierre BL).
- Desglose X por tipo BM1: x-cpu 4R+3Q, x-cpu2 4R+3Q, x-gpu 7Q, x-tpu 6R+1Q (solo descargaintelectual7 QUEUED). Desglose W: w-cpu 7C, w-cpu2 7C, w-gpu 7Q, w-tpu 7C.
- 🔥 **Cuota quemada 7/7: GPU used=0s reserved=0s (total 21600s = 6 h), TPU used=0s reserved=0s (total 72000s = 20 h), refresh 2026-12-19T00:00:00.000Z, quota_ok 7/7.** w-gpu y x-gpu QUEUED en las 7 cuentas: Kaggle sigue sin ceder GPU. TPU tampoco quema pese a w-tpu COMPLETE 7/7 y x-tpu 6R (así lo reporta la API de cuota, igual que en BL1).
- 🟡 kmap: el `ERROR` es status real de sesión devuelto por la API (confirmado en ronda 1 y retry ronda 2 de 6 targets), no fallo de lectura; persistente. Solo desintel QUEUED. No tocado, no cancelado.

## Tabla por cuenta (BM1, 18:37–18:54 MST)
| cuenta | W cpu/cpu2/gpu/tpu | X cpu/cpu2/gpu/tpu | kmap | GPU used/res | TPU used/res |
|---|---|---|---|---|---|
| desintel | C/C/Q/C | Q/Q/Q/R | QUEUED | 0s/0s | 0s/0s |
| descargaintelectual | C/C/Q/C | R/Q/Q/R | ERROR | 0s/0s | 0s/0s |
| felipeoctavi0 | C/C/Q/C | Q/R/Q/R | ERROR | 0s/0s | 0s/0s |
| eduardolicatero | C/C/Q/C | R/R/Q/R | ERROR | 0s/0s | 0s/0s |
| miguelmartinez119 | C/C/Q/C | Q/R/Q/R | ERROR | 0s/0s | 0s/0s |
| pabloalboreda | C/C/Q/C | R/Q/Q/R | ERROR | 0s/0s | 0s/0s |
| descargaintelectual7 | C/C/Q/C | R/R/Q/Q | ERROR | 0s/0s | 0s/0s |

(C=COMPLETE, R=RUNNING, Q=QUEUED. Cuota refresh 2026-12-19 en las 7; GPU total 21600s, TPU total 72000s por cuenta.)

- Evidencia: `bm1-censo.py`, `bm1-censo.log` (START 18:37:47 MST, RESUMEN_RONDA 1/2, CUOTA/TABLA por cuenta, `DIFF_VS_BL1` 3 cambios, `CENSO_BM1_DONE 1009.8 s`, END 18:54:38 MST rc=0), `bm1-censo.json` (`diff_vs_bl1` 3 cambios, quota_ok 7/7, resumen w 21C+7Q / x 14R+14Q), conteos locales 18:37:40 y 18:54:41 MST, `pgrep`/`ps` 18:37:37 y 18:54:41 MST, diff slug a slug vs `bl2-download-3.json` (1 cambio).
- Relevo: sin acción BM1 pendiente. Próximos COMPLETE entre los 14 RUNNING X; w/x-gpu QUEUED con cuota GPU 0 = GPU sin ceder; kmap 6 ERROR solo lectura seguimiento; wav840/markers31 sin cambio.
