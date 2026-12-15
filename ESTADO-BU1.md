# BU1 VOICEBOX SOLO KAGGLE — censo solo lectura (2026-12-15 02:19–02:29 MST, relevo BT)

- Alcance: cero cómputo en locales de Rubén (solo VM de orquestación + Kaggle API), cero push/cancel/descarga/parar nada, kmap intacto solo lectura (nunca tocado ni cancelado), credenciales solo por ruta `~/.kaggle/testing-accounts.json` (nunca impresas/valores).
- Método: `bt1-censo.py` adaptado a `bu1-censo.py` por sed (bt1→bu1/BT1→BU1, salida `bu1-censo.json`, diff vs `bt1-censo.json`, `CENSO_BU1_DONE`; revisión cazó y corrigió doble transformación sed que dejaba el diff contra sí mismo, `py_compile` OK con `~/.venv-kaggle/bin/python`), concurrencia 10. Corrida válida: START 02:19:37 MST, ronda 1 targets=70 (56 W/X + 7 kmap + 7 cuota), ronda 2 retry 7 (kmap ERROR), `CENSO_BU1_DONE 593.5 s`, END 02:29:34 MST rc=0. Lecturas repartidas 02:19–02:29 MST, no foto instantánea. Evidencia: `bu1-censo.log` + `bu1-censo.json` (`diff_vs_bt1` 13 cambios), `bu1-antes.txt`/`bu1-despues.txt`.
  - Intentos previos descartados (evidencia guardada, no usados en cifras): intento1 02:05 MST murió por timeout de dispatch del exec a mitad de ronda 1 (`bu1-censo-intento1.log/.json`); intento2 02:09–02:18 MST completó ronda 1 pero con 16 ProxyError de lectura (pabloalboreda + descargaintelectual7) y el proceso murió antes de ronda 2 por restart del servicio (`bu1-censo-intento2.log/.json`). La corrida válida 02:19 tuvo cero ProxyError.
- Vigilante/repush únicos, sin duplicar ni parar nada (verificado antes ~02:03 y después 02:30 MST; pids cambiaron por restart del servicio, siguen 1 y 1): vigilante pid4714 `x-kaggle-vigilante.py`, repush pid4716 `bash x-repush-loop.sh`. BU1 no lanzó ni paró ninguno.
- Conteo local solo lectura en `audios/continuo-kaggle/`: ANTES 02:05 y DESPUÉS 02:30 MST idénticos: wav=840, bytes=912,947,296, RIFF/WAVE 840/840, cero 0B, markers `.descargado`=31, `.part`=0, `.espera-descarga`=1 (`desintel-voicebox-x-cpu2/`). BU1 no descargó nada.
  - ⚠️ Markers 31/espera 1 ≠ cierre BT1 01:17 (34/2): entre BT1 y el ANTES BU1, el frente BU2/repush retiró 3 markers y 1 espera (no fue BU1; BU1 solo contó). wav/bytes/RIFF sin cambio.

## Resultado vs baseline BT (wav840, X 5C+5R+18Q, W 21C+7Q, kmap 7 ERROR, cuota 0)
| | Baseline BT | BU1 02:19–02:29 | Δ |
|---|---|---|---|
| W (28) | 21 COMPLETE + 7 QUEUED | **21 COMPLETE + 7 QUEUED** (w-gpu Q7/7) | 0 |
| X (28) | 5 COMPLETE + 5 RUNNING + 18 QUEUED | **1 COMPLETE + 11 RUNNING + 16 QUEUED** | **−4C +6R −2Q** |
| W+X (56) | 26C + 5R + 25Q | **22C + 11R + 23Q** | **−4C +6R −2Q** |
| kmap solo lectura (7) | 7 ERROR | **7 ERROR** | 0 |
| Cuota quemada GPU/TPU | used=0s reserved=0s 7/7, refresh 2026-12-19 | **used=0s reserved=0s 7/7, refresh 2026-12-19** | 0 |
| wav/bytes/RIFF/.part | 840 / 912,947,296 / 840/840 / 0 | **840 / 912,947,296 / 840/840 / 0** | 0 |
| markers/.espera | 34 / 2 (cierre BT1) | **31 / 1** | **−3 / −1 (BU2/repush, antes de BU1)** |

- 🟡 **Novedad real vs BT: SÍ Kaggle (oleada de relanzamiento X), NO audios nuevos.** `DIFF_VS_BT1` slug a slug: 13 cambios, todos X. COMPLETE→QUEUED 5 (relanzados por repush/BU2): desintel x-cpu, descargaintelectual x-cpu2, descargaintelectual x-tpu, miguelmartinez119 x-cpu2, pabloalboreda x-cpu2. RUNNING→COMPLETE 1: desintel x-cpu2 (único COMPLETE X actual; su `.espera-descarga` sigue presente, descarga es BU2/vigilante). QUEUED→RUNNING 7: desintel x-tpu, felipeoctavi0 x-cpu2, eduardolicatero x-cpu + x-cpu2 + x-tpu, pabloalboreda x-cpu, descargaintelectual7 x-cpu. Sin cambios W, kmap ni cuota; wav/bytes/RIFF/.part sin cambio.
- Desglose X por tipo BU1: x-cpu 6R+1Q, x-cpu2 1C+2R+4Q, x-gpu 7Q, x-tpu 3R+4Q. Desglose W: w-cpu 7C, w-cpu2 7C, w-gpu 7Q, w-tpu 7C.
- 🔥 **Cuota quemada 7/7: GPU used=0s reserved=0s (total 21600s = 6 h), TPU used=0s reserved=0s (total 72000s = 20 h), refresh 2026-12-19T00:00:00.000Z, quota_ok 7/7.** w-gpu y x-gpu QUEUED en las 7 cuentas: Kaggle sigue sin ceder GPU. TPU tampoco quema pese a w-tpu COMPLETE 7/7 y x-tpu 3R (así lo reporta la API de cuota, igual que en BT1).
- 🟡 kmap: el `ERROR` es status real de sesión devuelto por la API (confirmado en ronda 1 y retry ronda 2 de 7 targets), no fallo de lectura; sigue 7/7 ERROR, persistente. No tocado, no cancelado.

## Tabla por cuenta (BU1, 02:19–02:29 MST)
| cuenta | W cpu/cpu2/gpu/tpu | X cpu/cpu2/gpu/tpu | kmap | GPU used/res | TPU used/res |
|---|---|---|---|---|---|
| desintel | C/C/Q/C | Q/**C**/Q/R | ERROR | 0s/0s | 0s/0s |
| descargaintelectual | C/C/Q/C | R/Q/Q/Q | ERROR | 0s/0s | 0s/0s |
| felipeoctavi0 | C/C/Q/C | R/R/Q/Q | ERROR | 0s/0s | 0s/0s |
| eduardolicatero | C/C/Q/C | R/R/Q/R | ERROR | 0s/0s | 0s/0s |
| miguelmartinez119 | C/C/Q/C | R/Q/Q/Q | ERROR | 0s/0s | 0s/0s |
| pabloalboreda | C/C/Q/C | R/Q/Q/Q | ERROR | 0s/0s | 0s/0s |
| descargaintelectual7 | C/C/Q/C | R/Q/Q/R | ERROR | 0s/0s | 0s/0s |

(C=COMPLETE, R=RUNNING, Q=QUEUED. Cuota refresh 2026-12-19 en las 7; GPU total 21600s, TPU total 72000s por cuenta. Negrita = único COMPLETE X actual.)

- Evidencia: `bu1-censo.py`, `bu1-censo.log` (START 02:19:37 MST, RESUMEN_RONDA 1/2, CUOTA/TABLA por cuenta, `DIFF_VS_BT1` 13 cambios, `CENSO_BU1_DONE 593.5 s`, END 02:29:34 MST rc=0), `bu1-censo.json` (`diff_vs_bt1` 13 cambios, quota_ok 7/7, resumen w 21C+7Q / x 1C+11R+16Q), `bu1-antes.txt`/`bu1-despues.txt` (idénticos), intentos descartados `bu1-censo-intento1/2.log/.json`, `ps` antes/después.
- Relevo: sin acción BU1 pendiente. 11 RUNNING X en curso (próximos COMPLETE para BU2/vigilante, incl. desintel x-cpu2 ya COMPLETE con espera); 16 QUEUED X (7 x-gpu + 9 cpu/cpu2/tpu) esperando cupo; w/x-gpu QUEUED con cuota GPU 0 = GPU sin ceder; kmap 7 ERROR solo lectura seguimiento; wav840/markers31/espera1 al cierre BU1.
