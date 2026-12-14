# ESTADO-BE1 VOICEBOX SOLO KAGGLE — censo W/X + cuota quemada + kmap solo lectura (2026-12-14 12:32–12:42 MST)

- Alcance: cero cómputo locales Rubén, solo Kaggle API, cero push/cancel, cero audios no-Kaggle, kmap intacto (solo lectura, no tocado/cancelado), credenciales solo por ruta `~/.kaggle/testing-accounts.json` (nunca impresas), nada parado por BE1. No se tocó `ESTADO-BE.md`.
- Método: `bd1-censo.py` adaptado a `be1-censo.py` (diff vs `bd1-censo.json`, concurrencia 10, `py_compile` OK con `~/.venv-kaggle/bin/python`). Lanzado 12:32:16 MST, ronda 1 targets=70 (56 W/X + 7 kmap + 7 cuota), ronda 2 retry 6 kmap ERROR, `CENSO_BE1_DONE 601.6 s`, rc=0, fin 12:42:19 MST. Lecturas repartidas 12:32–12:42 MST, no foto instantánea (egress lento, ~50–90 s por llamada). Evidencia `be1-censo.log` + `be1-censo.json` (ts_utc 2026-12-14T19:32:17Z).
- Conteo local solo lectura 12:42 MST: wav=624, bytes_wav=684,045,852, RIFF/WAVE 624/624, markers `.descargado`=31, `.part`=0, `.espera-descarga`=0 en `audios/continuo-kaggle/` — idéntico al baseline BD cierre 12:24. Markers X: ninguno (el de `felipeoctavi0-voicebox-x-tpu` ya consumido por repush en BD).

## Resultado vs baseline BD cierre 12:24 MST
| | Baseline BD cierre 12:24 | BE1 12:32–12:42 | Δ |
|---|---|---|---|
| W (28) | 21 COMPLETE + 7 QUEUED | **21 COMPLETE + 7 QUEUED** (w-gpu Q7/7) | 0 |
| X (28) | 13 RUNNING + 14 QUEUED + 1 COMPLETE | **13 RUNNING + 15 QUEUED + 0 COMPLETE** | 1C→1Q (ver abajo) |
| W+X (56) | 22C + 13R + 21Q | **21C + 13R + 22Q** | 1C→1Q |
| kmap solo lectura (7) | 1 QUEUED + 6 ERROR | **1 QUEUED (desintel) + 6 ERROR** | 0 |
| Cuota quemada GPU/TPU | used=0s reserved=0s 7/7, refresh 2026-12-19 | **used=0s reserved=0s 7/7, refresh 2026-12-19** | 0 |
| wav/bytes/RIFF/markers/.part/.espera | 624 / 684,045,852 / 624 / 31 / 0 / 0 | **624 / 684,045,852 / 624 / 31 / 0 / 0** | 0 |

- 🟠 **Novedad real vs BD cierre: NO.** Ningún COMPLETE nuevo (W ni X), ningún cambio de cuota/kmap/wav. Único cambio slug a slug vs BD1 (`DIFF_VS_BD1`, 1 cambio): `felipeoctavi0 voicebox-x-tpu COMPLETE→QUEUED` — es la oleada siguiente ya contabilizada en el cierre BD (markers 32→31, repush consumió 1 oleada; su wav ya estaba en destino y el marker X ya no existe). BE1 solo confirma en vivo ese QUEUED; el conteo X vigente queda 13R+15Q+0C. Los 13 RUNNING X siguen en curso.
- Desglose X por tipo BE1: x-cpu 3R+4Q, x-cpu2 6R+1Q, x-gpu 7Q, x-tpu 4R+3Q+0C.
- 🔥 **Cuota quemada 7/7: GPU used=0s reserved=0s (total 21600s = 6 h), TPU used=0s reserved=0s (total 72000s = 20 h), refresh 2026-12-19T00:00:00.000Z, quota_ok 7/7.** w-gpu y x-gpu QUEUED en las 7 cuentas: Kaggle sigue sin ceder T4; la cuota GPU no quema porque nunca arranca. TPU tampoco quema pese a w-tpu COMPLETE 7/7 y x-tpu 4R (así lo reporta la API de cuota, igual que en BD1).
- 🟡 kmap: el `ERROR` es status real de sesión devuelto por la API (confirmado en ronda 1 y retry ronda 2 de 6 targets), no fallo de lectura; persistente en BD1 y BE1. Solo desintel QUEUED. No tocado.

## Tabla por cuenta (BE1, 12:32–12:42 MST)
| cuenta | W cpu/cpu2/gpu/tpu | X cpu/cpu2/gpu/tpu | kmap | GPU used/res | TPU used/res |
|---|---|---|---|---|---|
| desintel | C/C/Q/C | R/R/Q/Q | QUEUED | 0s/0s | 0s/0s |
| descargaintelectual | C/C/Q/C | Q/R/Q/R | ERROR | 0s/0s | 0s/0s |
| felipeoctavi0 | C/C/Q/C | R/Q/Q/Q | ERROR | 0s/0s | 0s/0s |
| eduardolicatero | C/C/Q/C | Q/R/Q/Q | ERROR | 0s/0s | 0s/0s |
| miguelmartinez119 | C/C/Q/C | R/R/Q/R | ERROR | 0s/0s | 0s/0s |
| pabloalboreda | C/C/Q/C | Q/R/Q/R | ERROR | 0s/0s | 0s/0s |
| descargaintelectual7 | C/C/Q/C | Q/R/Q/R | ERROR | 0s/0s | 0s/0s |

(C=COMPLETE, R=RUNNING, Q=QUEUED; `data={}` = QUEUED, enum omitido por SDK. Cuota refresh 2026-12-19 en las 7. Sin COMPLETE X en BE1.)

- Evidencia: `be1-censo.py`, `be1-censo.log` (START 12:32:16 MST, RESUMEN_RONDA 1/2, CUOTA/TABLA por cuenta, `DIFF_VS_BD1` 1 cambio ya en BD, `CENSO_BE1_DONE 601.6 s`, END 12:42:19 MST rc=0), `be1-censo.json` (`diff_vs_bd1` 1 cambio, quota_ok 7/7, resumen w 21C+7Q / x 13R+15Q).
- Relevo: sin acción BE1 pendiente. Vigilar (BE2/vigilante): próximos COMPLETE entre los 13 RUNNING X; w/x-gpu QUEUED con cuota GPU 0 = T4 sin ceder; kmap 6 ERROR solo lectura seguimiento.
