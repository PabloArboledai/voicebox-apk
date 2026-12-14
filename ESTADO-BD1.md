# ESTADO-BD1 VOICEBOX SOLO KAGGLE — censo W/X + cuota quemada + kmap solo lectura (2026-12-14 11:40–11:48 MST)

- Alcance: cero cómputo locales Rubén, solo Kaggle API, cero push/cancel, cero audios no-Kaggle, kmap intacto (solo lectura, no tocado/cancelado), credenciales solo por ruta `~/.kaggle/testing-accounts.json` (nunca impresas), nada parado por BD1.
- Método: `bc1-censo.py` adaptado a `bd1-censo.py` (diff vs `bc1-censo.json`, concurrencia 10, `py_compile` OK con `~/.venv-kaggle/bin/python`). Lanzado 11:41:57 MST (ronda 1 targets=70 = 56 W/X + 7 kmap + 7 cuota); el exec cortó a los 180 s con parcial incremental guardado, reanudado 11:46:06 MST desde ese parcial (ronda 1 targets=27 faltantes/ERROR, ronda 2 retry 6 kmap ERROR), `CENSO_BD1_DONE 132.8 s` (tramo reanudado), rc=0, fin 11:48:20 MST. Lecturas repartidas 11:41–11:48 MST, no foto instantánea. Evidencia `bd1-censo.log` + `bd1-censo.json` (ts_utc 2026-12-14T18:41:58Z).
- Loops: vigilante pid1963 y repush pid1965 vivos únicos verificados 11:41 y 11:48 MST (elapsed 02:05 a las 11:48), no tocados.
- Conteo local solo lectura 11:41 y 11:48 MST: wav=624, bytes_wav=684,045,852, RIFF/WAVE 624/624, markers `.descargado`=32, `.part`=0, `.espera-descarga`=0 en `audios/continuo-kaggle/` — idéntico al baseline BC cierre 11:38. Único marker X: `felipeoctavi0-voicebox-x-tpu`.

## Resultado vs baseline BC cierre 11:38 MST
| | Baseline BC cierre 11:38 | BD1 11:41–11:48 | Δ |
|---|---|---|---|
| W (28) | 21 COMPLETE + 7 QUEUED | **21 COMPLETE + 7 QUEUED** (w-gpu Q7/7) | 0 |
| X (28) | 13 RUNNING + 14 QUEUED + 1 COMPLETE | **13 RUNNING + 14 QUEUED + 1 COMPLETE** | 0 |
| W+X (56) | 22C + 13R + 21Q | **22C + 13R + 21Q** | 0 |
| kmap solo lectura (7) | 1 QUEUED + 6 ERROR | **1 QUEUED (desintel) + 6 ERROR** | 0 |
| Cuota quemada GPU/TPU | used=0s reserved=0s 7/7, refresh 2026-12-19 | **used=0s reserved=0s 7/7, refresh 2026-12-19** | 0 |
| wav/bytes/RIFF/markers/.part/.espera | 624 / 684,045,852 / 624 / 32 / 0 / 0 | **624 / 684,045,852 / 624 / 32 / 0 / 0** | 0 |

- 🟠 **Novedad real vs BC cierre: NO.** Ningún COMPLETE X nuevo, ningún cambio W/X/kmap/cuota/wav. El único COMPLETE X sigue siendo `felipeoctavi0/voicebox-x-tpu`, ya conocido, con marker y wav en destino. Los 13 RUNNING X siguen en curso.
- Desglose X por tipo BD1: x-cpu 3R+4Q, x-cpu2 6R+1Q, x-gpu 7Q, x-tpu 4R+2Q+1C — idéntico al último barrido BC2 #4 (11:36–11:38 MST).
- 🟠 Diff slug a slug vs BC1 (`DIFF_VS_BC1`, 2 cambios, kmap y cuota sin cambios), ambos ya contabilizados dentro de la ventana BC, no novedad BD1: `desintel x-cpu QUEUED→RUNNING` (ya reflejado en el 3R+4Q de x-cpu del barrido BC2 #4) y `eduardolicatero x-cpu COMPLETE→QUEUED` (descargado por BC2 + REPUSH5 11:12, oleada siguiente QUEUED).
- 🔥 **Cuota quemada 7/7: GPU used=0s reserved=0s (total 21600s = 6 h), TPU used=0s reserved=0s (total 72000s = 20 h), refresh 2026-12-19T00:00:00.000Z, quota_ok 7/7.** w-gpu y x-gpu QUEUED en las 7 cuentas: Kaggle sigue sin ceder T4; la cuota GPU no quema porque nunca arranca. TPU tampoco quema pese a w-tpu COMPLETE 7/7 y x-tpu 4R+1C (así lo reporta la API de cuota, igual que en BC1).
- 🟡 kmap: el `ERROR` es status real de sesión devuelto por la API (confirmado en ronda 1 y retry ronda 2 de 6 targets), no fallo de lectura; persistente en BC1 y BD1. Solo desintel QUEUED. No tocado.

## Tabla por cuenta (BD1, 11:41–11:48 MST)
| cuenta | W cpu/cpu2/gpu/tpu | X cpu/cpu2/gpu/tpu | kmap | GPU used/res | TPU used/res |
|---|---|---|---|---|---|
| desintel | C/C/Q/C | R/R/Q/Q | QUEUED | 0s/0s | 0s/0s |
| descargaintelectual | C/C/Q/C | Q/R/Q/R | ERROR | 0s/0s | 0s/0s |
| felipeoctavi0 | C/C/Q/C | R/Q/Q/**C** | ERROR | 0s/0s | 0s/0s |
| eduardolicatero | C/C/Q/C | Q/R/Q/Q | ERROR | 0s/0s | 0s/0s |
| miguelmartinez119 | C/C/Q/C | R/R/Q/R | ERROR | 0s/0s | 0s/0s |
| pabloalboreda | C/C/Q/C | Q/R/Q/R | ERROR | 0s/0s | 0s/0s |
| descargaintelectual7 | C/C/Q/C | Q/R/Q/R | ERROR | 0s/0s | 0s/0s |

(C=COMPLETE, R=RUNNING, Q=QUEUED; `data={}` = QUEUED, enum omitido por SDK. Cuota refresh 2026-12-19 en las 7. COMPLETE X en negrita: felipeoctavi0 x-tpu con marker, ya conocido.)

- Evidencia: `bd1-censo.py`, `bd1-censo.log` (START 11:41:57 MST, corte exec 180 s, RESUME 11:46:06 MST, RESUMEN_RONDA 1/2, CUOTA/TABLA por cuenta, `DIFF_VS_BC1` 2 cambios ya en BC, `CENSO_BD1_DONE`, END 11:48:20 MST rc=0, conteos locales y loops), `bd1-censo.json` (`diff_vs_bc1` 2 cambios, quota_ok 7/7, resumen w 21C+7Q / x 13R+14Q+1C).
- Relevo: sin acción BD1 pendiente. Vigilar (BD2/vigilante): próximos COMPLETE entre los 13 RUNNING X; w/x-gpu QUEUED con cuota GPU 0 = T4 sin ceder; kmap 6 ERROR solo lectura seguimiento.
