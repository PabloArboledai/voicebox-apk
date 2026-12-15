# BS1b VOICEBOX SOLO KAGGLE — censo solo lectura (2026-12-15 00:26–00:41 MST, relevo BR; BS1 cortado por restart)

- Alcance: cero cómputo en locales de Rubén (solo VM de orquestación + Kaggle API), cero audios no-Kaggle, cero push/cancel/descarga/parar nada, kmap intacto solo lectura (no cancelado), credenciales solo por ruta `~/.kaggle/testing-accounts.json` (nunca impresas/valores).
- BS1 previo: ronda 1 00:05:48–~00:20 MST (X2C+8R+17Q+1ERROR proxy, kmap 7ERROR, cuota 0s/0s 7/7) y ronda 2 retry de 8 targets cortada por restart, sin `ESTADO-BS1.md`. BS1b rehízo censo completo fresco.
- Método BS1b: `bs1-censo.py` adaptado a `bs1b-censo.py` (renombres bs1→bs1b/BS1→BS1b, salida `bs1b-censo.json`, diff sigue vs `br1-censo.json`, `CENSO_BS1B_DONE`; grep verificado), concurrencia 10, `py_compile` OK con `~/.venv-kaggle/bin/python`. START 00:26:09 MST, ronda 1 targets=70 (56 W/X + 7 kmap + 7 cuota), ronda 2 retry 8 (7 kmap ERROR + eduardolicatero x-cpu ERROR→QUEUED), `CENSO_BS1B_DONE 937.7 s`, END 00:41:48 MST rc=0. Lecturas repartidas 00:26–00:41 MST, no foto instantánea. Evidencia: `bs1b-censo.log` + `bs1b-censo.json` (`diff_vs_br1` 6 cambios).
- Vigilante/repush únicos, sin duplicar ni parar nada (verificado antes ~00:25 y después 00:42 MST): vigilante wrapper pid3096 / python pid3100 `x-kaggle-vigilante.py` (1). Repush: el pid3142 citado en el encargo ya no existía al verificar; repush vivo único pid9200 `bash x-repush-loop.sh` desde 00:26 MST (log `bs-repush.log`). BS1b no lanzó ni paró ninguno.
- Conteo local solo lectura en `audios/continuo-kaggle/`: ANTES ~00:26 y DESPUÉS 00:42 MST idénticos: wav=840, bytes=912,947,296, RIFF/WAVE 840/840, cero 0B, markers `.descargado`=31, `.part`=0, `.espera-descarga`=2 (`desintel-voicebox-x-cpu/`, `miguelmartinez119-voicebox-x-cpu2/`). BS1b no descargó nada.

## Resultado vs baseline BR cierre 23:56 MST Dec14
| | Baseline BR cierre 23:56 | BS1b 00:26–00:41 | Δ |
|---|---|---|---|
| W (28) | 21 COMPLETE + 7 QUEUED | **21 COMPLETE + 7 QUEUED** (w-gpu Q7/7) | 0 |
| X (28) | 10 RUNNING + 15 QUEUED + 3 COMPLETE | **8 RUNNING + 18 QUEUED + 2 COMPLETE** | **−2R +3Q −1C** |
| W+X (56) | 24C + 10R + 22Q | **23C + 8R + 25Q** | **−1C −2R +3Q** |
| kmap solo lectura (7) | 1 QUEUED + 6 ERROR | **7 ERROR** | **−1Q +1ERROR** |
| Cuota quemada GPU/TPU | used=0s reserved=0s 7/7, refresh 2026-12-19 | **used=0s reserved=0s 7/7, refresh 2026-12-19** | 0 |
| wav/bytes/RIFF/.part | 840 / 912,947,296 / 840/840 / 0 | **840 / 912,947,296 / 840/840 / 0** | 0 |
| markers/.espera | 31 / 3 | **31 / 2** | 0 / −1 |

- 🟡 **Novedad real vs BR: SÍ Kaggle, NO audios.** `DIFF_VS_BR1` slug a slug vs censo BR1 (23:22–23:35): 6 cambios. RUNNING→COMPLETE nuevos (2): `desintel voicebox-x-cpu`, `miguelmartinez119 voicebox-x-cpu2`. Re-pusheados tras COMPLETE (oleadas vigilante/repush entre BR y BS): COMPLETE→QUEUED (3: miguelmartinez119 x-tpu, pabloalboreda x-tpu, descargaintelectual7 x-cpu2). kmap: desintel QUEUED→ERROR (único que quedaba QUEUED). Sin cambios W ni cuota; wav/bytes/RIFF/markers sin cambio. Los 2 COMPLETE actuales ya tienen 18 wav c/u en destino, sin marker `.descargado`, ambos con `.espera-descarga`; su oleada/descarga anti-duplicado es tarea BS2/vigilante/repush, no BS1b.
- Desglose X por tipo BS1b: x-cpu 1C+3R+3Q, x-cpu2 1C+3R+3Q, x-gpu 7Q, x-tpu 2R+5Q. Desglose W: w-cpu 7C, w-cpu2 7C, w-gpu 7Q, w-tpu 7C.
- 🔥 **Cuota quemada 7/7: GPU used=0s reserved=0s (total 21600s = 6 h), TPU used=0s reserved=0s (total 72000s = 20 h), refresh 2026-12-19T00:00:00.000Z, quota_ok 7/7.** w-gpu y x-gpu QUEUED en las 7 cuentas: Kaggle sigue sin ceder GPU. TPU tampoco quema pese a w-tpu COMPLETE 7/7 y x-tpu 2R (así lo reporta la API de cuota, igual que en BR1).
- 🟡 kmap: el `ERROR` es status real de sesión devuelto por la API (confirmado en ronda 1 y retry ronda 2 de 7 targets), no fallo de lectura; ahora 7/7 ERROR, persistente. No tocado, no cancelado.

## Tabla por cuenta (BS1b, 00:26–00:41 MST)
| cuenta | W cpu/cpu2/gpu/tpu | X cpu/cpu2/gpu/tpu | kmap | GPU used/res | TPU used/res |
|---|---|---|---|---|---|
| desintel | C/C/Q/C | **C**/R/Q/Q | ERROR | 0s/0s | 0s/0s |
| descargaintelectual | C/C/Q/C | R/R/Q/R | ERROR | 0s/0s | 0s/0s |
| felipeoctavi0 | C/C/Q/C | R/Q/Q/Q | ERROR | 0s/0s | 0s/0s |
| eduardolicatero | C/C/Q/C | Q/Q/Q/Q | ERROR | 0s/0s | 0s/0s |
| miguelmartinez119 | C/C/Q/C | R/**C**/Q/Q | ERROR | 0s/0s | 0s/0s |
| pabloalboreda | C/C/Q/C | Q/R/Q/Q | ERROR | 0s/0s | 0s/0s |
| descargaintelectual7 | C/C/Q/C | Q/Q/Q/R | ERROR | 0s/0s | 0s/0s |

(C=COMPLETE, R=RUNNING, Q=QUEUED. Cuota refresh 2026-12-19 en las 7; GPU total 21600s, TPU total 72000s por cuenta. Negrita = COMPLETE actual X, RUNNING→COMPLETE vs censo BR1.)

- Evidencia: `bs1b-censo.py`, `bs1b-censo.log` (START 00:26:09 MST, RESUMEN_RONDA 1/2, CUOTA/TABLA por cuenta, `DIFF_VS_BR1` 6 cambios, `CENSO_BS1B_DONE 937.7 s`, END 00:41:48 MST rc=0), `bs1b-censo.json` (`diff_vs_br1` 6 cambios, quota_ok 7/7, resumen w 21C+7Q / x 8R+18Q+2C), `bs1-censo.log/json` (ronda 1 previa cortada), conteos locales ~00:26 y 00:42 MST, `ps` antes/después.
- Relevo: sin acción BS1b pendiente. Oleada de los 2 COMPLETE X sin marker (ambos con `.espera-descarga`, BS2/vigilante, bajo lock repush pid9200); próximos COMPLETE entre los 8 RUNNING X; 18 QUEUED X (7 x-gpu + 11 cpu/cpu2/tpu) esperando cupo; w/x-gpu QUEUED con cuota GPU 0 = GPU sin ceder; kmap 7 ERROR solo lectura seguimiento; wav840/markers31/espera2 al cierre BS1b.
