# BQ1 VOICEBOX SOLO KAGGLE — censo solo lectura (2026-12-14 21:41–21:57 MST, relevo BP)

- Alcance: cero cómputo en locales de Rubén (solo VM de orquestación + Kaggle API), cero audios no-Kaggle, cero push/cancel/descarga/parar nada, kmap intacto solo lectura (no cancelado), credenciales solo por ruta `~/.kaggle/testing-accounts.json` (nunca impresas/valores).
- Método: `bp1-censo.py` adaptado a `bq1-censo.py` (solo renombres BP1→BQ1/bp1→bq1, salida `bq1-censo.json`, diff previo `bo1-censo.json`→`bp1-censo.json`, clave `diff_vs_bo1`→`diff_vs_bp1`, `DIFF_VS_BO1`→`DIFF_VS_BP1`, `CENSO_BP1_DONE`→`CENSO_BQ1_DONE`; residuos bp1 solo en referencias intencionales al diff, diff verificado), concurrencia 10, `py_compile` OK con `~/.venv-kaggle/bin/python`. START 21:41:47 MST, ronda 1 targets=70 (56 W/X + 7 kmap + 7 cuota), ronda 2 retry 7 (6 kmap ERROR + 1 W ERROR transitorio de lectura, resuelto COMPLETE), `CENSO_BQ1_DONE 933.5 s`, END 21:57:22 MST rc=0. Lecturas repartidas 21:41–21:57 MST, no foto instantánea. Evidencia: `bq1-censo.log` + `bq1-censo.json` (ts_utc 2026-12-15T04:41:48.519753+00:00).
- Vigilante/repush únicos vivos (verificado 21:41 y 21:57 MST, `pgrep` exacto anclado + `ps`): vigilante `439370 /home/hatch/.venv-kaggle/bin/python x-kaggle-vigilante.py` (1, elapsed 17:16 al cierre), repush `439647 bash x-repush-loop.sh` (1, elapsed 16:56). Relanzados únicos 21:40 MST tras morir los viejos (2528/2533); sin duplicados, nada parado por BQ1.
- Conteo local solo lectura en `audios/continuo-kaggle/`:
  - ANTES 21:41:18 MST: wav=840, bytes=912,947,296, RIFF/WAVE 840/840, cero 0B, markers `.descargado`=31, `.part`=0, `.espera-descarga`=5.
  - DESPUÉS 21:57:35 MST: wav=840, bytes=912,947,296, RIFF/WAVE 840/840, cero 0B, markers=31, `.part`=0, `.espera-descarga`=5. BQ1 no descargó nada; sin cambio local durante la ventana.

## Resultado vs baseline BP cierre 21:38 MST
| | Baseline BP cierre 21:38 | BQ1 21:41–21:57 | Δ |
|---|---|---|---|
| W (28) | 21 COMPLETE + 7 QUEUED | **21 COMPLETE + 7 QUEUED** (w-gpu Q7/7) | 0 |
| X (28) | 16 RUNNING + 7 QUEUED + 5 COMPLETE | **14 RUNNING + 7 QUEUED + 7 COMPLETE** | **+2C −2R** |
| W+X (56) | 26C + 16R + 14Q | **28C + 14R + 14Q** | **+2C −2R** |
| kmap solo lectura (7) | 1 QUEUED + 6 ERROR | **1 QUEUED (desintel) + 6 ERROR** | 0 |
| Cuota quemada GPU/TPU | used=0s reserved=0s 7/7, refresh 2026-12-19 | **used=0s reserved=0s 7/7, refresh 2026-12-19** | 0 |
| wav/bytes/RIFF/markers/.part/.espera | 840 / 912,947,296 / 840/840 / 31 / 0 / 5 | **840 / 912,947,296 / 840/840 / 31 / 0 / 5** | 0 |
| vigilante/repush | pid439370 / pid439647 únicos (relanzados 21:40) | **pid439370 / pid439647 únicos** | 0 |

- 🟢 **Novedad real vs BP cierre: SÍ, 2 COMPLETE nuevos X.** `DIFF_VS_BP1` slug a slug vs censo BP1: 3 cambios RUNNING→COMPLETE (`felipeoctavi0 voicebox-x-cpu2`, `eduardolicatero voicebox-x-cpu`, `eduardolicatero voicebox-x-cpu2`); el de felipeoctavi0 ya estaba contado en el baseline BP cierre (5C, detectado por BP2), así que la novedad neta vs BP cierre es **+2C: `eduardolicatero voicebox-x-cpu` y `eduardolicatero voicebox-x-cpu2`**. Sin cambios W, kmap ni cuota; wav/markers/espera sin cambio al cierre BQ1. Los 2 COMPLETE nuevos ya tienen 18 wav c/u en destino (`eduardolicatero-voicebox-x-cpu/`, `eduardolicatero-voicebox-x-cpu2/`), sin marker `.descargado` y sin `.espera-descarga` a las 21:57 MST; su oleada/descarga anti-duplicado es tarea BQ2/vigilante/repush, no BQ1. Los 5 COMPLETE de BP siguen COMPLETE, con `.espera-descarga` (5) y sin marker.
- Desglose X por tipo BQ1: x-cpu 2R+5C, x-cpu2 5R+2C, x-gpu 7Q, x-tpu 6R+1C. Desglose W: w-cpu 7C, w-cpu2 7C, w-gpu 7Q, w-tpu 7C.
- 🔥 **Cuota quemada 7/7: GPU used=0s reserved=0s (total 21600s = 6 h), TPU used=0s reserved=0s (total 72000s = 20 h), refresh 2026-12-19T00:00:00.000Z, quota_ok 7/7.** w-gpu y x-gpu QUEUED en las 7 cuentas: Kaggle sigue sin ceder GPU. TPU tampoco quema pese a w-tpu COMPLETE 7/7 y x-tpu 6R+1C (así lo reporta la API de cuota, igual que en BP1).
- 🟡 kmap: el `ERROR` es status real de sesión devuelto por la API (confirmado en ronda 1 y retry ronda 2 de 6 targets), no fallo de lectura; persistente. Solo desintel QUEUED. No tocado, no cancelado.

## Tabla por cuenta (BQ1, 21:41–21:57 MST)
| cuenta | W cpu/cpu2/gpu/tpu | X cpu/cpu2/gpu/tpu | kmap | GPU used/res | TPU used/res |
|---|---|---|---|---|---|
| desintel | C/C/Q/C | R/R/Q/C | QUEUED | 0s/0s | 0s/0s |
| descargaintelectual | C/C/Q/C | C/R/Q/R | ERROR | 0s/0s | 0s/0s |
| felipeoctavi0 | C/C/Q/C | R/C/Q/R | ERROR | 0s/0s | 0s/0s |
| eduardolicatero | C/C/Q/C | **C**/**C**/Q/R | ERROR | 0s/0s | 0s/0s |
| miguelmartinez119 | C/C/Q/C | R/R/Q/R | ERROR | 0s/0s | 0s/0s |
| pabloalboreda | C/C/Q/C | C/R/Q/R | ERROR | 0s/0s | 0s/0s |
| descargaintelectual7 | C/C/Q/C | C/R/Q/R | ERROR | 0s/0s | 0s/0s |

(C=COMPLETE, R=RUNNING, Q=QUEUED. Cuota refresh 2026-12-19 en las 7; GPU total 21600s, TPU total 72000s por cuenta. Negrita = COMPLETE nuevo vs BP cierre; felipeoctavi0 x-cpu2 ya estaba en el baseline BP cierre.)

- Evidencia: `bq1-censo.py`, `bq1-censo.log` (START 21:41:47 MST, RESUMEN_RONDA 1/2, CUOTA/TABLA por cuenta, `DIFF_VS_BP1` 3 cambios, `CENSO_BQ1_DONE 933.5 s`, END 21:57:22 MST rc=0), `bq1-censo.json` (`diff_vs_bp1` 3 cambios, quota_ok 7/7, resumen w 21C+7Q / x 14R+7Q+7C), conteos locales 21:41:18 y 21:57:35 MST, `pgrep`/`ps` 21:41 y 21:57 MST.
- Relevo: sin acción BQ1 pendiente. Oleada de los 7 COMPLETE X sin marker (5 con `.espera-descarga` + 2 eduardolicatero sin espera, BQ2/vigilante, bajo lock repush pid439647); próximos COMPLETE entre los 14 RUNNING X; w/x-gpu QUEUED con cuota GPU 0 = GPU sin ceder; kmap 6 ERROR solo lectura seguimiento; wav840/markers31 sin cambio al cierre BQ1.
