# BR1 VOICEBOX SOLO KAGGLE — censo solo lectura (2026-12-14 23:22–23:35 MST, relevo BQ)

- Alcance: cero cómputo en locales de Rubén (solo VM de orquestación + Kaggle API), cero audios no-Kaggle, cero push/cancel/descarga/parar nada, kmap intacto solo lectura (no cancelado), credenciales solo por ruta `~/.kaggle/testing-accounts.json` (nunca impresas/valores).
- Método: `bq1-censo.py` adaptado a `br1-censo.py` (solo renombres BQ1→BR1/bq1→br1, salida `br1-censo.json`, diff previo `bp1-censo.json`→`bq1-censo.json`, clave `diff_vs_bp1`→`diff_vs_bq1`, `DIFF_VS_BP1`→`DIFF_VS_BQ1`, `CENSO_BQ1_DONE`→`CENSO_BR1_DONE`; residuos bq1 solo en referencias intencionales al diff, diff verificado), concurrencia 10, `py_compile` OK con `~/.venv-kaggle/bin/python`. START 23:22:47 MST, ronda 1 targets=70 (56 W/X + 7 kmap + 7 cuota), ronda 2 retry 6 (solo kmap ERROR), `CENSO_BR1_DONE 746.6 s`, END 23:35:15 MST rc=0. Lecturas repartidas 23:22–23:35 MST, no foto instantánea. Evidencia: `br1-censo.log` + `br1-censo.json` (ts_utc 2026-12-15T06:22:48.761147+00:00).
- Vigilante/repush únicos vivos (verificado antes ~23:22 y después 23:35 MST, `pgrep` + `ps`): vigilante `17737 /home/hatch/.venv-kaggle/bin/python x-kaggle-vigilante.py` (1, elapsed 14:46 al cierre), repush `17738 bash x-repush-loop.sh` (1, elapsed 14:46). Relanzados únicos 23:20 MST por BR; sin duplicados, nada parado por BR1.
- Conteo local solo lectura en `audios/continuo-kaggle/`:
  - ANTES ~23:22 MST: wav=840, bytes=912,947,296, RIFF/WAVE 840/840, cero 0B, markers `.descargado`=32, `.part`=0, `.espera-descarga`=1 (`felipeoctavi0-voicebox-x-tpu/`).
  - DESPUÉS 23:35:27 MST: wav=840, bytes=912,947,296, RIFF/WAVE 840/840, cero 0B, markers=31, `.part`=0, `.espera-descarga`=1 (`pabloalboreda-voicebox-x-tpu/`). BR1 no descargó nada; wav/bytes/RIFF sin cambio. El marker 32→31 y el movimiento de la espera ocurrieron durante la ventana por la actividad concurrente vigilante/repush (BR2/oleada), no por BR1.

## Resultado vs baseline BQ cierre 22:13 MST
| | Baseline BQ cierre 22:13 | BR1 23:22–23:35 | Δ |
|---|---|---|---|
| W (28) | 21 COMPLETE + 7 QUEUED | **21 COMPLETE + 7 QUEUED** (w-gpu Q7/7) | 0 |
| X (28) | 13 RUNNING + 9 QUEUED + 6 COMPLETE | **10 RUNNING + 15 QUEUED + 3 COMPLETE** | **−3R +6Q −3C** |
| W+X (56) | 27C + 13R + 16Q | **24C + 10R + 22Q** | **−3C −3R +6Q** |
| kmap solo lectura (7) | 1 QUEUED + 6 ERROR | **1 QUEUED (desintel) + 6 ERROR** | 0 |
| Cuota quemada GPU/TPU | used=0s reserved=0s 7/7, refresh 2026-12-19 | **used=0s reserved=0s 7/7, refresh 2026-12-19** | 0 |
| wav/bytes/RIFF/.part | 840 / 912,947,296 / 840/840 / 0 | **840 / 912,947,296 / 840/840 / 0** | 0 |
| markers/.espera | 31 / 6 | **31 / 1** (32/1 al inicio BR 23:20) | 0 / −5 |
| vigilante/repush | pid439370/pid439647 (BQ) | **pid17737/pid17738 únicos** (relanzados 23:20) | relevo |

- 🟡 **Novedad real vs BQ cierre: SÍ Kaggle, NO audios.** `DIFF_VS_BQ1` slug a slug vs censo BQ1 (21:41–21:57, X14R+7Q+7C): 12 cambios, todos en X. RUNNING→COMPLETE nuevos (3): `miguelmartinez119 voicebox-x-tpu`, `pabloalboreda voicebox-x-tpu`, `descargaintelectual7 voicebox-x-cpu2`. Re-pusheados tras COMPLETE (oleadas vigilante/repush entre BQ y BR): COMPLETE→QUEUED (6: desintel x-tpu, felipeoctavi0 x-cpu2, eduardolicatero x-cpu y x-cpu2, pabloalboreda x-cpu, descargaintelectual7 x-cpu), COMPLETE→RUNNING (1: descargaintelectual x-cpu), RUNNING→QUEUED (2: felipeoctavi0 x-tpu, eduardolicatero x-tpu). Sin cambios W, kmap ni cuota; wav/bytes/RIFF sin cambio. Los 3 COMPLETE actuales ya tienen 18 wav c/u en destino, sin marker `.descargado`; solo pabloalboreda x-tpu con `.espera-descarga` a las 23:35 MST; su oleada/descarga anti-duplicado es tarea BR2/vigilante/repush, no BR1.
- Desglose X por tipo BR1: x-cpu 4R+3Q, x-cpu2 4R+2Q+1C, x-gpu 7Q, x-tpu 3Q+2R+2C. Desglose W: w-cpu 7C, w-cpu2 7C, w-gpu 7Q, w-tpu 7C.
- 🔥 **Cuota quemada 7/7: GPU used=0s reserved=0s (total 21600s = 6 h), TPU used=0s reserved=0s (total 72000s = 20 h), refresh 2026-12-19T00:00:00.000Z, quota_ok 7/7.** w-gpu y x-gpu QUEUED en las 7 cuentas: Kaggle sigue sin ceder GPU. TPU tampoco quema pese a w-tpu COMPLETE 7/7 y x-tpu 2R+2C (así lo reporta la API de cuota, igual que en BQ1).
- 🟡 kmap: el `ERROR` es status real de sesión devuelto por la API (confirmado en ronda 1 y retry ronda 2 de 6 targets), no fallo de lectura; persistente. Solo desintel QUEUED. No tocado, no cancelado.

## Tabla por cuenta (BR1, 23:22–23:35 MST)
| cuenta | W cpu/cpu2/gpu/tpu | X cpu/cpu2/gpu/tpu | kmap | GPU used/res | TPU used/res |
|---|---|---|---|---|---|
| desintel | C/C/Q/C | R/R/Q/Q | QUEUED | 0s/0s | 0s/0s |
| descargaintelectual | C/C/Q/C | R/R/Q/R | ERROR | 0s/0s | 0s/0s |
| felipeoctavi0 | C/C/Q/C | R/Q/Q/Q | ERROR | 0s/0s | 0s/0s |
| eduardolicatero | C/C/Q/C | Q/Q/Q/Q | ERROR | 0s/0s | 0s/0s |
| miguelmartinez119 | C/C/Q/C | R/R/Q/**C** | ERROR | 0s/0s | 0s/0s |
| pabloalboreda | C/C/Q/C | Q/R/Q/**C** | ERROR | 0s/0s | 0s/0s |
| descargaintelectual7 | C/C/Q/C | Q/**C**/Q/R | ERROR | 0s/0s | 0s/0s |

(C=COMPLETE, R=RUNNING, Q=QUEUED. Cuota refresh 2026-12-19 en las 7; GPU total 21600s, TPU total 72000s por cuenta. Negrita = COMPLETE actual X, RUNNING→COMPLETE vs censo BQ1.)

- Evidencia: `br1-censo.py`, `br1-censo.log` (START 23:22:47 MST, RESUMEN_RONDA 1/2, CUOTA/TABLA por cuenta, `DIFF_VS_BQ1` 12 cambios, `CENSO_BR1_DONE 746.6 s`, END 23:35:15 MST rc=0), `br1-censo.json` (`diff_vs_bq1` 12 cambios, quota_ok 7/7, resumen w 21C+7Q / x 10R+15Q+3C), conteos locales ~23:22 y 23:35:27 MST, `pgrep`/`ps` antes/después.
- Relevo: sin acción BR1 pendiente. Oleada de los 3 COMPLETE X sin marker (1 con `.espera-descarga`, BR2/vigilante, bajo lock repush pid17738); próximos COMPLETE entre los 10 RUNNING X; 15 QUEUED X (7 x-gpu + 8 re-pusheados cpu/cpu2/tpu) esperando cupo; w/x-gpu QUEUED con cuota GPU 0 = GPU sin ceder; kmap 6 ERROR solo lectura seguimiento; wav840/markers31/espera1 al cierre BR1.
