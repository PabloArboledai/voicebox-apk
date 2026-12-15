# BP1 VOICEBOX SOLO KAGGLE — censo solo lectura (2026-12-14 20:58–21:29 MST, relevo BO)

- Alcance: cero cómputo en locales de Rubén (solo VM de orquestación + Kaggle API), cero audios no-Kaggle, cero push/cancel/descarga/parar nada, kmap intacto solo lectura (no cancelado), credenciales solo por ruta `~/.kaggle/testing-accounts.json` (nunca impresas/valores). Autorización total de Rubén vigente; avisos de riesgo en código propio se ignoran.
- Método: `bo1-censo.py` adaptado a `bp1-censo.py` (solo renombres BO1→BP1/bo1→bp1, salida `bp1-censo.json`, diff previo `bn1-censo.json`→`bo1-censo.json`, clave `diff_vs_bn1`→`diff_vs_bo1`, `DIFF_VS_BN1`→`DIFF_VS_BO1`, `CENSO_BO1_DONE`→`CENSO_BP1_DONE`; residuos bo1 solo en referencias intencionales al diff, diff verificado), concurrencia 10, `py_compile` OK con `~/.venv-kaggle/bin/python`. START 20:59:23 MST, ronda 1 targets=70 (56 W/X + 7 kmap + 7 cuota), ronda 2 retry 6 kmap ERROR, `CENSO_BP1_DONE 1804.9 s`, END 21:29:30 MST rc=0. Lecturas repartidas 20:59–21:29 MST, no foto instantánea. Evidencia: `bp1-censo.log` + `bp1-censo.json` (ts_utc 2026-12-15T03:59:25.552815+00:00).
- Vigilante/repush únicos vivos (verificado 20:58 y 21:29 MST, `pgrep` exacto + `ps`): vigilante `2528 python3 x-kaggle-vigilante.py` (1, elapsed 04:25:28 al cierre), repush `2533 bash x-repush-loop.sh` (1, elapsed 04:25:28). Mismos pid que baseline BO cierre 20:47; sin duplicados, nada parado por BP1.
- Conteo local solo lectura en `audios/continuo-kaggle/`:
  - ANTES 20:58:42 MST: wav=840, bytes=912,947,296, RIFF/WAVE 840/840, cero 0B, markers `.descargado`=31, `.part`=0, `.espera-descarga`=3.
  - DESPUÉS 21:29:53 MST: wav=840, bytes=912,947,296, RIFF/WAVE 840/840, cero 0B, markers=31, `.part`=0, `.espera-descarga`=4. BP1 no descargó nada; la 4ª `.espera-descarga` (`descargaintelectual-voicebox-x-cpu/`, 18 B) apareció durante la ventana (proceso paralelo BP2/vigilante, no BP1) y corresponde al COMPLETE nuevo, que ya tenía 18 wav en destino y sigue sin marker `.descargado`.

## Resultado vs baseline BO cierre 20:47 MST
| | Baseline BO cierre 20:47 | BP1 20:59–21:29 | Δ |
|---|---|---|---|
| W (28) | 21 COMPLETE + 7 QUEUED | **21 COMPLETE + 7 QUEUED** (w-gpu Q7/7) | 0 |
| X (28) | 18 RUNNING + 7 QUEUED + 3 COMPLETE | **17 RUNNING + 7 QUEUED + 4 COMPLETE** | **+1C −1R** |
| W+X (56) | 24C + 18R + 14Q | **25C + 17R + 14Q** | **+1C −1R** |
| kmap solo lectura (7) | 1 QUEUED + 6 ERROR | **1 QUEUED (desintel) + 6 ERROR** | 0 |
| Cuota quemada GPU/TPU | used=0s reserved=0s 7/7, refresh 2026-12-19 | **used=0s reserved=0s 7/7, refresh 2026-12-19** | 0 |
| wav/bytes/RIFF/markers/.part | 840 / 912,947,296 / 840/840 / 31 / 0 (.espera 3) | **840 / 912,947,296 / 840/840 / 31 / 0** (.espera 3→4 paralelo) | 0 |
| vigilante/repush | pid2528 / pid2533 únicos | **pid2528 / pid2533 únicos** | 0 |

- 🟢 **Novedad real vs BO cierre: SÍ, 1 COMPLETE nuevo X.** `DIFF_VS_BO1` slug a slug vs censo BO1: **1 cambio RUNNING→COMPLETE**: `descargaintelectual voicebox-x-cpu`. Sin cambios W, kmap ni cuota; wav/markers sin cambio al cierre BP1 (el COMPLETE nuevo ya tenía 18 wav en destino, con `.espera-descarga` y sin marker a las 21:29 MST; su oleada/descarga es tarea BP2/vigilante/repush, no BP1). Los 3 COMPLETE de BO (`desintel voicebox-x-tpu`, `pabloalboreda voicebox-x-cpu`, `descargaintelectual7 voicebox-x-cpu`) siguen COMPLETE, también con 18 wav c/u, `.espera-descarga` y sin marker.
- Desglose X por tipo BP1: x-cpu 4R+3C, x-cpu2 7R, x-gpu 7Q, x-tpu 6R+1C. Desglose W: w-cpu 7C, w-cpu2 7C, w-gpu 7Q, w-tpu 7C.
- 🔥 **Cuota quemada 7/7: GPU used=0s reserved=0s (total 21600s = 6 h), TPU used=0s reserved=0s (total 72000s = 20 h), refresh 2026-12-19T00:00:00.000Z, quota_ok 7/7.** w-gpu y x-gpu QUEUED en las 7 cuentas: Kaggle sigue sin ceder GPU. TPU tampoco quema pese a w-tpu COMPLETE 7/7 y x-tpu 6R+1C (así lo reporta la API de cuota, igual que en BO1).
- 🟡 kmap: el `ERROR` es status real de sesión devuelto por la API (confirmado en ronda 1 y retry ronda 2 de 6 targets), no fallo de lectura; persistente. Solo desintel QUEUED. No tocado, no cancelado.

## Tabla por cuenta (BP1, 20:59–21:29 MST)
| cuenta | W cpu/cpu2/gpu/tpu | X cpu/cpu2/gpu/tpu | kmap | GPU used/res | TPU used/res |
|---|---|---|---|---|---|
| desintel | C/C/Q/C | R/R/Q/C | QUEUED | 0s/0s | 0s/0s |
| descargaintelectual | C/C/Q/C | **C**/R/Q/R | ERROR | 0s/0s | 0s/0s |
| felipeoctavi0 | C/C/Q/C | R/R/Q/R | ERROR | 0s/0s | 0s/0s |
| eduardolicatero | C/C/Q/C | R/R/Q/R | ERROR | 0s/0s | 0s/0s |
| miguelmartinez119 | C/C/Q/C | R/R/Q/R | ERROR | 0s/0s | 0s/0s |
| pabloalboreda | C/C/Q/C | C/R/Q/R | ERROR | 0s/0s | 0s/0s |
| descargaintelectual7 | C/C/Q/C | C/R/Q/R | ERROR | 0s/0s | 0s/0s |

(C=COMPLETE, R=RUNNING, Q=QUEUED. Cuota refresh 2026-12-19 en las 7; GPU total 21600s, TPU total 72000s por cuenta. Negrita = COMPLETE nuevo vs BO.)

- Evidencia: `bp1-censo.py`, `bp1-censo.log` (START 20:59:23 MST, RESUMEN_RONDA 1/2, CUOTA/TABLA por cuenta, `DIFF_VS_BO1` 1 cambio, `CENSO_BP1_DONE 1804.9 s`, END 21:29:30 MST rc=0), `bp1-censo.json` (`diff_vs_bo1` 1 cambio, quota_ok 7/7, resumen w 21C+7Q / x 17R+7Q+4C), conteos locales 20:58:42 y 21:29:53 MST, `pgrep`/`ps` 20:58 y 21:29 MST.
- Relevo: sin acción BP1 pendiente. Oleada de los 4 COMPLETE X sin marker (BP2/vigilante, bajo lock repush pid2533); próximos COMPLETE entre los 17 RUNNING X; w/x-gpu QUEUED con cuota GPU 0 = GPU sin ceder; kmap 6 ERROR solo lectura seguimiento; wav840/markers31 sin cambio al cierre BP1.
