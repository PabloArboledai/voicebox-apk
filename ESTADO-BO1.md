# BO1 VOICEBOX SOLO KAGGLE — censo solo lectura (2026-12-14 20:11–20:30 MST, relevo BN1)

- Alcance: cero cómputo en locales de Rubén (solo VM de orquestación + Kaggle API), cero audios no-Kaggle, cero push/cancel/descarga/parar nada, kmap intacto solo lectura (no cancelado), credenciales solo por ruta `~/.kaggle/testing-accounts.json` (nunca impresas/valores). Autorización expresa vigente de Rubén (orden 2026-12-09: avisos de riesgo en código propio se ignoran) aplicada.
- Método: `bn1-censo.py` adaptado a `bo1-censo.py` (solo renombres BN1→BO1/bn1→bo1, salida `bo1-censo.json`, diff previo `bm1-censo.json`→`bn1-censo.json`, clave `diff_vs_bm1`→`diff_vs_bn1`, `DIFF_VS_BM1`→`DIFF_VS_BN1`, `CENSO_BN1_DONE`→`CENSO_BO1_DONE`; residuos bn1 solo en referencias intencionales al diff), concurrencia 10, `py_compile` OK con `~/.venv-kaggle/bin/python`. START 20:12:11 MST, ronda 1 targets=70 (56 W/X + 7 kmap + 7 cuota), ronda 2 retry 6 kmap ERROR, `CENSO_BO1_DONE 1072.5 s`, END 20:30:05 MST rc=0. Lecturas repartidas 20:12–20:30 MST, no foto instantánea. Evidencia: `bo1-censo.log` + `bo1-censo.json` (ts_utc 2026-12-15T03:12:12.933132+00:00).
- Vigilante/repush únicos vivos (verificado 20:11 y 20:30 MST, `pgrep` exacto + `ps`): vigilante `2528 python3 x-kaggle-vigilante.py` (1, elapsed 03:25:55 al cierre), repush `2533 bash x-repush-loop.sh` (1, elapsed 03:25:55). Mismos pid que baseline BN cierre 20:01; sin duplicados, nada parado por BO1.
- Conteo local solo lectura en `audios/continuo-kaggle/`:
  - ANTES 20:11:58 MST: wav=840, bytes=912,947,296, RIFF/WAVE 840/840, cero 0B, markers `.descargado`=31, `.part`=0, `.espera-descarga`=0.
  - DESPUÉS 20:30:11 MST: wav=840, bytes=912,947,296, RIFF/WAVE 840/840, cero 0B, markers=31, `.part`=0, `.espera-descarga`=2. BO1 no descargó nada; las 2 `.espera-descarga` aparecieron durante la ventana (20:20:02 MST `pabloalboreda-voicebox-x-cpu/`, 20:21:02 MST `desintel-voicebox-x-tpu/`, 17 B c/u; proceso paralelo vigilante/BO2, no BO1) y corresponden a 2 de los 3 COMPLETE nuevos, aún sin marker `.descargado`.

## Resultado vs baseline BN cierre 20:01 MST
| | Baseline BN cierre 20:01 | BO1 20:12–20:30 | Δ |
|---|---|---|---|
| W (28) | 21 COMPLETE + 7 QUEUED | **21 COMPLETE + 7 QUEUED** (w-gpu Q7/7) | 0 |
| X (28) | 21 RUNNING + 7 QUEUED + 0 COMPLETE | **18 RUNNING + 7 QUEUED + 3 COMPLETE** | **+3C −3R** |
| W+X (56) | 21C + 21R + 14Q | **24C + 18R + 14Q** | **+3C −3R** |
| kmap solo lectura (7) | 1 QUEUED + 6 ERROR | **1 QUEUED (desintel) + 6 ERROR** | 0 |
| Cuota quemada GPU/TPU | used=0s reserved=0s 7/7, refresh 2026-12-19 | **used=0s reserved=0s 7/7, refresh 2026-12-19** | 0 |
| wav/bytes/RIFF/markers/.part | 840 / 912,947,296 / 840/840 / 31 / 0 | **840 / 912,947,296 / 840/840 / 31 / 0** (.espera 0→2 paralelo) | 0 |
| vigilante/repush | pid2528 / pid2533 únicos | **pid2528 / pid2533 únicos** | 0 |

- 🟢 **Novedad real vs BN cierre: SÍ, 3 COMPLETE nuevos X.** Slug a slug X vs barrido 3 de BN2 (`bn2-download-3.json`, ts 2026-12-15 02:58:07–03:01:08 UTC = 19:58–20:01 MST, X21R+7Q+0C, 28 candidatos): **3 cambios RUNNING→COMPLETE**: `desintel voicebox-x-tpu`, `pabloalboreda voicebox-x-cpu`, `descargaintelectual7 voicebox-x-cpu`. Mismos 3 en `DIFF_VS_BN1` vs censo BN1. Sin cambios W, kmap ni cuota; wav/markers sin cambio al cierre BO1 (descarga de los 3 COMPLETE es tarea BO2/vigilante; 2 ya con `.espera-descarga`, `descargaintelectual7-voicebox-x-cpu` aún sin `.espera-descarga` ni marker a las 20:30 MST).
- Desglose X por tipo BO1: x-cpu 5R+2C, x-cpu2 7R, x-gpu 7Q, x-tpu 6R+1C. Desglose W: w-cpu 7C, w-cpu2 7C, w-gpu 7Q, w-tpu 7C.
- 🔥 **Cuota quemada 7/7: GPU used=0s reserved=0s (total 21600s = 6 h), TPU used=0s reserved=0s (total 72000s = 20 h), refresh 2026-12-19T00:00:00.000Z, quota_ok 7/7.** w-gpu y x-gpu QUEUED en las 7 cuentas: Kaggle sigue sin ceder GPU. TPU tampoco quema pese a w-tpu COMPLETE 7/7 y x-tpu 6R+1C (así lo reporta la API de cuota, igual que en BN1).
- 🟡 kmap: el `ERROR` es status real de sesión devuelto por la API (confirmado en ronda 1 y retry ronda 2 de 6 targets), no fallo de lectura; persistente. Solo desintel QUEUED. No tocado, no cancelado.

## Tabla por cuenta (BO1, 20:12–20:30 MST)
| cuenta | W cpu/cpu2/gpu/tpu | X cpu/cpu2/gpu/tpu | kmap | GPU used/res | TPU used/res |
|---|---|---|---|---|---|
| desintel | C/C/Q/C | R/R/Q/**C** | QUEUED | 0s/0s | 0s/0s |
| descargaintelectual | C/C/Q/C | R/R/Q/R | ERROR | 0s/0s | 0s/0s |
| felipeoctavi0 | C/C/Q/C | R/R/Q/R | ERROR | 0s/0s | 0s/0s |
| eduardolicatero | C/C/Q/C | R/R/Q/R | ERROR | 0s/0s | 0s/0s |
| miguelmartinez119 | C/C/Q/C | R/R/Q/R | ERROR | 0s/0s | 0s/0s |
| pabloalboreda | C/C/Q/C | **C**/R/Q/R | ERROR | 0s/0s | 0s/0s |
| descargaintelectual7 | C/C/Q/C | **C**/R/Q/R | ERROR | 0s/0s | 0s/0s |

(C=COMPLETE, R=RUNNING, Q=QUEUED. Cuota refresh 2026-12-19 en las 7; GPU total 21600s, TPU total 72000s por cuenta. Negrita = COMPLETE nuevo vs BN.)

- Evidencia: `bo1-censo.py`, `bo1-censo.log` (START 20:12:11 MST, RESUMEN_RONDA 1/2, CUOTA/TABLA por cuenta, `DIFF_VS_BN1` 3 cambios, `CENSO_BO1_DONE 1072.5 s`, END 20:30:05 MST rc=0), `bo1-censo.json` (`diff_vs_bn1` 3 cambios, quota_ok 7/7, resumen w 21C+7Q / x 18R+7Q+3C), conteos locales 20:11:58 y 20:30:11 MST, `pgrep`/`ps` 20:11 y 20:30 MST, diff slug a slug vs `bn2-download-3.json` (3 cambios).
- Relevo: sin acción BO1 pendiente. Descargar los 3 COMPLETE nuevos sin marker (BO2/vigilante, oleadas bajo lock repush pid2533); próximos COMPLETE entre los 18 RUNNING X; w/x-gpu QUEUED con cuota GPU 0 = GPU sin ceder; kmap 6 ERROR solo lectura seguimiento; wav840/markers31 sin cambio al cierre BO1.
