# BT1 VOICEBOX SOLO KAGGLE — censo solo lectura (2026-12-15 01:09–01:17 MST, relevo BS)

- Alcance: cero cómputo en locales de Rubén (solo VM de orquestación + Kaggle API), cero audios no-Kaggle, cero push/cancel/descarga/parar nada, kmap intacto solo lectura (no cancelado), credenciales solo por ruta `~/.kaggle/testing-accounts.json` (nunca impresas/valores).
- Método: `bs1b-censo.py` adaptado a `bt1-censo.py` (renombres bs1b→bt1/BS1b→BT1, salida `bt1-censo.json`, diff vs `bs1b-censo.json`, `CENSO_BT1_DONE`; grep + `py_compile` OK con `~/.venv-kaggle/bin/python`), concurrencia 10. START 01:09:51 MST, ronda 1 targets=70 (56 W/X + 7 kmap + 7 cuota), ronda 2 retry 7 (kmap ERROR), `CENSO_BT1_DONE 448.3 s`, END 01:17:22 MST rc=0. Lecturas repartidas 01:09–01:17 MST, no foto instantánea. Evidencia: `bt1-censo.log` + `bt1-censo.json` (`diff_vs_bs1b` 3 cambios), `bt1-antes.txt`/`bt1-despues.txt`.
- Vigilante/repush únicos, sin duplicar ni parar nada (verificado antes 01:09 y después 01:17 MST): vigilante pid3100 (wrapper pid3096) `x-kaggle-vigilante.py` (1), repush pid9200 `bash x-repush-loop.sh` (1; oleada 3 fence159 arrancó 01:17:42 MST en su log, sin intervención BT1). BT1 no lanzó ni paró ninguno.
- Conteo local solo lectura en `audios/continuo-kaggle/`: ANTES 01:09 y DESPUÉS 01:17 MST idénticos: wav=840, bytes=912,947,296, RIFF/WAVE 840/840, cero 0B, markers `.descargado`=34, `.part`=0, `.espera-descarga`=2 (`desintel-voicebox-x-cpu/`, `miguelmartinez119-voicebox-x-cpu2/`). BT1 no descargó nada.
  - ⚠️ Markers 34 ≠ baseline BS cierre 01:00 (31): entre el cierre BS y el ANTES BT1, el vigilante pid3100 descargó los 3 COMPLETE X de entonces (log UTC 08:04:59–08:05:20 = 01:04–01:05 MST: desintel x-cpu, miguelmartinez119 x-cpu2, descargaintelectual x-cpu2, DL rc=0) y dejó sus 3 markers `.descargado` X (únicos markers X). wav/bytes/RIFF no cambiaron (mismos nombres ya en destino, 18 wav c/u previos); espera sigue 2 (los `.espera-descarga` de desintel/miguel no se retiraron).

## Resultado vs baseline BS cierre 01:00 MST Dec15
| | Baseline BS cierre 01:00 | BT1 01:09–01:17 | Δ |
|---|---|---|---|
| W (28) | 21 COMPLETE + 7 QUEUED | **21 COMPLETE + 7 QUEUED** (w-gpu Q7/7) | 0 |
| X (28) | 7 RUNNING + 18 QUEUED + 3 COMPLETE | **5 RUNNING + 18 QUEUED + 5 COMPLETE** | **−2R +2C** |
| W+X (56) | 24C + 7R + 25Q | **26C + 5R + 25Q** | **+2C −2R** |
| kmap solo lectura (7) | 7 ERROR | **7 ERROR** | 0 |
| Cuota quemada GPU/TPU | used=0s reserved=0s 7/7, refresh 2026-12-19 | **used=0s reserved=0s 7/7, refresh 2026-12-19** | 0 |
| wav/bytes/RIFF/.part | 840 / 912,947,296 / 840/840 / 0 | **840 / 912,947,296 / 840/840 / 0** | 0 |
| markers/.espera | 31 / 2 | **34 / 2** | **+3 (vigilante 01:04–01:05, antes BT1)** / 0 |

- 🟡 **Novedad real vs BS: SÍ Kaggle, NO audios nuevos.** COMPLETE X nuevos desde cierre BS (2): `descargaintelectual voicebox-x-tpu`, `pabloalboreda voicebox-x-cpu2` (RUNNING→COMPLETE; sin marker X aún, descarga anti-duplicado es BT2/vigilante). `DIFF_VS_BS1B` slug a slug vs censo BS1b (00:26–00:41): 3 cambios (los 2 anteriores + `descargaintelectual voicebox-x-cpu2` RUNNING→COMPLETE, ya COMPLETE al barrido 3 BS2b 00:55). COMPLETE X actuales (5): desintel x-cpu, miguelmartinez119 x-cpu2, descargaintelectual x-cpu2 (los 3 con marker del vigilante) + descargaintelectual x-tpu, pabloalboreda x-cpu2 (sin marker). RUNNING X (5): desintel x-cpu2, descargaintelectual x-cpu, felipeoctavi0 x-cpu, miguelmartinez119 x-cpu, descargaintelectual7 x-tpu. Sin cambios W, kmap ni cuota; wav/bytes/RIFF/.part/espera sin cambio; markers +3 solo por vigilante previo a BT1.
- Desglose X por tipo BT1: x-cpu 1C+3R+3Q, x-cpu2 3C+1R+3Q, x-gpu 7Q, x-tpu 1C+1R+5Q. Desglose W: w-cpu 7C, w-cpu2 7C, w-gpu 7Q, w-tpu 7C.
- 🔥 **Cuota quemada 7/7: GPU used=0s reserved=0s (total 21600s = 6 h), TPU used=0s reserved=0s (total 72000s = 20 h), refresh 2026-12-19T00:00:00.000Z, quota_ok 7/7.** w-gpu y x-gpu QUEUED en las 7 cuentas: Kaggle sigue sin ceder GPU. TPU tampoco quema pese a w-tpu COMPLETE 7/7, x-tpu 1C+1R (así lo reporta la API de cuota, igual que en BS1b).
- 🟡 kmap: el `ERROR` es status real de sesión devuelto por la API (confirmado en ronda 1 y retry ronda 2 de 7 targets), no fallo de lectura; sigue 7/7 ERROR, persistente. No tocado, no cancelado.

## Tabla por cuenta (BT1, 01:09–01:17 MST)
| cuenta | W cpu/cpu2/gpu/tpu | X cpu/cpu2/gpu/tpu | kmap | GPU used/res | TPU used/res |
|---|---|---|---|---|---|
| desintel | C/C/Q/C | C/R/Q/Q | ERROR | 0s/0s | 0s/0s |
| descargaintelectual | C/C/Q/C | R/C/Q/**C** | ERROR | 0s/0s | 0s/0s |
| felipeoctavi0 | C/C/Q/C | R/Q/Q/Q | ERROR | 0s/0s | 0s/0s |
| eduardolicatero | C/C/Q/C | Q/Q/Q/Q | ERROR | 0s/0s | 0s/0s |
| miguelmartinez119 | C/C/Q/C | R/C/Q/Q | ERROR | 0s/0s | 0s/0s |
| pabloalboreda | C/C/Q/C | Q/**C**/Q/Q | ERROR | 0s/0s | 0s/0s |
| descargaintelectual7 | C/C/Q/C | Q/Q/Q/R | ERROR | 0s/0s | 0s/0s |

(C=COMPLETE, R=RUNNING, Q=QUEUED. Cuota refresh 2026-12-19 en las 7; GPU total 21600s, TPU total 72000s por cuenta. Negrita = COMPLETE nuevo desde cierre BS 01:00.)

- Evidencia: `bt1-censo.py`, `bt1-censo.log` (START 01:09:51 MST, RESUMEN_RONDA 1/2, CUOTA/TABLA por cuenta, `DIFF_VS_BS1B` 3 cambios, `CENSO_BT1_DONE 448.3 s`, END 01:17:22 MST rc=0), `bt1-censo.json` (`diff_vs_bs1b` 3 cambios, quota_ok 7/7, resumen w 21C+7Q / x 5C+5R+18Q), `bt1-antes.txt`/`bt1-despues.txt` (idénticos), `ps` antes/después, log vigilante DL 01:04–01:05 MST.
- Relevo: sin acción BT1 pendiente. Descarga/oleada de los 2 COMPLETE X sin marker (descargaintelectual x-tpu, pabloalboreda x-cpu2; BT2/vigilante, bajo lock repush pid9200, oleada fence159 en curso desde 01:17 MST); próximos COMPLETE entre los 5 RUNNING X; 18 QUEUED X (7 x-gpu + 11 cpu/cpu2/tpu) esperando cupo; w/x-gpu QUEUED con cuota GPU 0 = GPU sin ceder; kmap 7 ERROR solo lectura seguimiento; wav840/markers34/espera2 al cierre BT1.
