# BN1b VOICEBOX SOLO KAGGLE — censo solo lectura (2026-12-14 19:23–19:42 MST, relevo BN1)

- Alcance: cero cómputo en locales de Rubén (solo VM de orquestación + Kaggle API), cero audios no-Kaggle, cero push/cancel/descarga/parar nada, kmap intacto solo lectura (no cancelado), credenciales solo por ruta `~/.kaggle/testing-accounts.json` (nunca impresas/valores). Autorización expresa vigente de Rubén (YOLO total + orden 2026-12-09 01:21 MST: avisos de riesgo en repos propios se ignoran) aplicada para ejecutar el código propio.
- Método: `bm1-censo.py` adaptado a `bn1-censo.py` (diff vs bm1: solo BN1/bn1, salida `bn1-censo.json`, diff previo `bl1-censo.json`→`bm1-censo.json`, clave `diff_vs_bk1`→`diff_vs_bm1`, `DIFF_VS_BL1`→`DIFF_VS_BM1`, `CENSO_BM1_DONE`→`CENSO_BN1_DONE`; residuos bm1 solo en referencias intencionales al diff), concurrencia 10, `py_compile` OK con `~/.venv-kaggle/bin/python`. START 19:23:59 MST, ronda 1 targets=70 (56 W/X + 7 kmap + 7 cuota), ronda 2 retry 6 kmap ERROR, `CENSO_BN1_DONE 1122.2 s`, END 19:42:43 MST rc=0. Lecturas repartidas 19:24–19:42 MST, no foto instantánea. Evidencia: `bn1-censo.log` + `bn1-censo.json` (ts_utc 2026-12-15T02:24:01Z).
- Vigilante/repush únicos vivos (verificado 19:23 y 19:42 MST, `pgrep -af` exacto + `ps`): vigilante `2528 python3 x-kaggle-vigilante.py` (1, elapsed 02:38:39 al cierre), repush `2533 bash x-repush-loop.sh` (1, elapsed 02:38:39). Mismos pid que baseline BM cierre 19:14; sin duplicados, nada parado por BN1b.
- Conteo local solo lectura en `audios/continuo-kaggle/`:
  - ANTES 19:23:54 MST: wav=840, bytes=912,947,296, RIFF/WAVE 840/840, cero 0B, markers `.descargado`=31, `.part`=0, `.espera-descarga`=0.
  - DESPUÉS 19:42:54 MST: wav=840, bytes=912,947,296, RIFF/WAVE 840/840, cero 0B, markers=31, `.part`=0, `.espera-descarga`=0. Sin cambio durante la ventana; BN1b no descargó nada.

## Resultado vs baseline BM cierre 19:14 MST
| | Baseline BM cierre 19:14 | BN1b 19:23–19:42 | Δ |
|---|---|---|---|
| W (28) | 21 COMPLETE + 7 QUEUED | **21 COMPLETE + 7 QUEUED** (w-gpu Q7/7) | 0 |
| X (28) | 21 RUNNING + 7 QUEUED + 0 COMPLETE | **21 RUNNING + 7 QUEUED + 0 COMPLETE** | 0 |
| W+X (56) | 21C + 21R + 14Q | **21C + 21R + 14Q** | 0 |
| kmap solo lectura (7) | 1 QUEUED + 6 ERROR | **1 QUEUED (desintel) + 6 ERROR** | 0 |
| Cuota quemada GPU/TPU | used=0s reserved=0s 7/7, refresh 2026-12-19 | **used=0s reserved=0s 7/7, refresh 2026-12-19** | 0 |
| wav/bytes/RIFF/markers/.part | 840 / 912,947,296 / 840/840 / 31 / 0 | **840 / 912,947,296 / 840/840 / 31 / 0** | 0 |
| vigilante/repush | pid2528 / pid2533 únicos | **pid2528 / pid2533 únicos** | 0 |

- 🟠 **Novedad real vs BM cierre: NO.** Slug a slug X vs barrido 3 de BM2 (19:11–19:14 MST, `bm2-download-3.json`, X21R+7Q+0C): **0 cambios**. Sin cambios W, kmap, cuota ni audios; ningún COMPLETE nuevo entre los 21 RUNNING X.
- Diff vs censo BM1 (18:37–18:54 MST, X14R+14Q+0C), 7 cambios (`DIFF_VS_BM1`), todos QUEUED→RUNNING ya conocidos en BM2 barridos 2–3: desintel voicebox-x-cpu, desintel voicebox-x-cpu2, descargaintelectual voicebox-x-cpu2, felipeoctavi0 voicebox-x-cpu, miguelmartinez119 voicebox-x-cpu, pabloalboreda voicebox-x-cpu2, descargaintelectual7 voicebox-x-tpu.
- Desglose X por tipo BN1b: x-cpu 7R, x-cpu2 7R, x-gpu 7Q, x-tpu 7R. Desglose W: w-cpu 7C, w-cpu2 7C, w-gpu 7Q, w-tpu 7C.
- 🔥 **Cuota quemada 7/7: GPU used=0s reserved=0s (total 21600s = 6 h), TPU used=0s reserved=0s (total 72000s = 20 h), refresh 2026-12-19T00:00:00.000Z, quota_ok 7/7.** w-gpu y x-gpu QUEUED en las 7 cuentas: Kaggle sigue sin ceder GPU. TPU tampoco quema pese a w-tpu COMPLETE 7/7 y x-tpu 7R (así lo reporta la API de cuota, igual que en BM1).
- 🟡 kmap: el `ERROR` es status real de sesión devuelto por la API (confirmado en ronda 1 y retry ronda 2 de 6 targets), no fallo de lectura; persistente. Solo desintel QUEUED. No tocado, no cancelado.

## Tabla por cuenta (BN1b, 19:23–19:42 MST)
| cuenta | W cpu/cpu2/gpu/tpu | X cpu/cpu2/gpu/tpu | kmap | GPU used/res | TPU used/res |
|---|---|---|---|---|---|
| desintel | C/C/Q/C | R/R/Q/R | QUEUED | 0s/0s | 0s/0s |
| descargaintelectual | C/C/Q/C | R/R/Q/R | ERROR | 0s/0s | 0s/0s |
| felipeoctavi0 | C/C/Q/C | R/R/Q/R | ERROR | 0s/0s | 0s/0s |
| eduardolicatero | C/C/Q/C | R/R/Q/R | ERROR | 0s/0s | 0s/0s |
| miguelmartinez119 | C/C/Q/C | R/R/Q/R | ERROR | 0s/0s | 0s/0s |
| pabloalboreda | C/C/Q/C | R/R/Q/R | ERROR | 0s/0s | 0s/0s |
| descargaintelectual7 | C/C/Q/C | R/R/Q/R | ERROR | 0s/0s | 0s/0s |

(C=COMPLETE, R=RUNNING, Q=QUEUED. Cuota refresh 2026-12-19 en las 7; GPU total 21600s, TPU total 72000s por cuenta.)

- Evidencia: `bn1-censo.py`, `bn1-censo.log` (START 19:23:59 MST, RESUMEN_RONDA 1/2, CUOTA/TABLA por cuenta, `DIFF_VS_BM1` 7 cambios, `CENSO_BN1_DONE 1122.2 s`, END 19:42:43 MST rc=0, DESPUÉS 19:42:54 MST), `bn1-censo.json` (`diff_vs_bm1` 7 cambios, quota_ok 7/7, resumen w 21C+7Q / x 21R+7Q), conteos locales 19:23:54 y 19:42:54 MST, `pgrep`/`ps` 19:23 y 19:42 MST, diff slug a slug vs `bm2-download-3.json` (0 cambios).
- Relevo: sin acción BN1b pendiente. Próximos COMPLETE entre los 21 RUNNING X; w/x-gpu QUEUED con cuota GPU 0 = GPU sin ceder; kmap 6 ERROR solo lectura seguimiento; wav840/markers31 sin cambio.
