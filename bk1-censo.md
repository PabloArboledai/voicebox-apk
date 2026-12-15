# BK1 VOICEBOX SOLO KAGGLE — censo solo lectura (2026-12-14 17:10–17:20 MST)

- Alcance: cero cómputo en locales de Rubén (Lenovo/HP/etc. nada; solo VM de orquestación + Kaggle API), cero audios no-Kaggle, cero push/cancel/parar nada, kmap intacto solo lectura, credenciales solo por ruta `~/.kaggle/testing-accounts.json` (nunca impresas).
- Método: `bj1-censo.py` adaptado a `bk1-censo.py` (diff vs `bj1-censo.json`, concurrencia 10, `py_compile` OK con `~/.venv-kaggle/bin/python`). START 17:10:35 MST, ronda 1 targets=70 (56 W/X + 7 kmap + 7 cuota), ronda 2 retry 6 kmap ERROR, `CENSO_BK1_DONE 547.9 s`, END 17:19:44 MST rc=0. Lecturas repartidas 17:10–17:19 MST, no foto instantánea. Evidencia: `bk1-censo.log` + `bk1-censo.json` (ts_utc 2026-12-15T00:10:36Z).
- Vigilante/repush únicos vivos (verificado 17:10 y 17:19–17:20 MST, `pgrep -af` exacto): vigilante `2528 python3 x-kaggle-vigilante.py` (1), repush `2533 bash x-repush-loop.sh` (1). Mismos pid que baseline BJ cierre 17:06; sin duplicados, nada parado por BK1. Hijos de descarga del vigilante (`kaggle kernels output …`) activos para los 6 COMPLETE X (ver abajo).
- Conteo local solo lectura en `audios/continuo-kaggle/`:
  - ANTES 17:10:18 MST: wav=779, bytes_wav=833,138,774, RIFF/WAVE 779/779, markers `.descargado`=31, `.part`=0, `.espera-descarga`=6.
  - DESPUÉS 17:19:49 MST: wav=791, bytes_wav=849,599,718, RIFF/WAVE 791/791, markers=31, `.part`=0, `.espera-descarga`=6 (las mismas 6 carpetas). +12 wav / +16,460,944 bytes durante la ventana: descarga del vigilante, BK1 no descargó nada.

## Resultado vs baseline BJ cierre 17:06 MST
| | Baseline BJ cierre 17:06 | BK1 17:10–17:19 | Δ |
|---|---|---|---|
| W (28) | 21 COMPLETE + 7 QUEUED | **21 COMPLETE + 7 QUEUED** (w-gpu Q7/7) | 0 |
| X (28) | 12 RUNNING + 13 QUEUED + 3 COMPLETE | **9 RUNNING + 13 QUEUED + 6 COMPLETE** | −3R, 0Q, +3C |
| W+X (56) | 24C + 12R + 20Q | **27C + 9R + 20Q** | +3C, −3R |
| kmap solo lectura (7) | 1 QUEUED + 6 ERROR | **1 QUEUED (desintel) + 6 ERROR** | 0 |
| Cuota quemada GPU/TPU | used=0s reserved=0s 7/7, refresh 2026-12-19 | **used=0s reserved=0s 7/7, refresh 2026-12-19** | 0 |
| wav/bytes/RIFF/markers/.part | 774 / 831,020,410 / — / 31 / 0 | **791 / 849,599,718 / 791 / 31 / 0** (después) | +17 / +18,579,308 / — / 0 / 0 |
| vigilante/repush | pid2528 / pid2533 únicos | **pid2528 / pid2533 únicos** | 0 |

- 🟢 **Novedad real vs BJ cierre: SÍ.** 3 COMPLETE X nuevos (RUNNING→COMPLETE, `DIFF_VS_BJ1` slug a slug, 3 cambios): **desintel x-cpu2, felipeoctavi0 x-cpu, miguelmartinez119 x-cpu**. Sin oleadas C→Q en esta ventana; sin cambios W, kmap ni cuota.
- Los 6 COMPLETE X al cierre BK1 (17:19 MST, solo lectura), todos **sin marker `.descargado` y con `.espera-descarga`**, con wav ya en carpeta y descarga del vigilante en curso: desintel x-cpu2 (11 wav), descargaintelectual x-cpu2 (18), felipeoctavi0 x-cpu (15), miguelmartinez119 x-cpu (14), pabloalboreda x-cpu2 (12), descargaintelectual7 x-tpu (11). BK2/vigilante: no reintentar DL si el marker aparece (guarda anti-reintento).
- Desglose X por tipo BK1: x-cpu 5R+2C, x-cpu2 1R+3Q+3C, x-gpu 7Q, x-tpu 3R+3Q+1C. Desglose W: w-cpu 7C, w-cpu2 7C, w-gpu 7Q, w-tpu 7C.
- 🔥 **Cuota quemada 7/7: GPU used=0s reserved=0s (total 21600s = 6 h), TPU used=0s reserved=0s (total 72000s = 20 h), refresh 2026-12-19T00:00:00.000Z, quota_ok 7/7.** w-gpu y x-gpu QUEUED en las 7 cuentas: Kaggle sigue sin ceder T4. TPU tampoco quema pese a w-tpu COMPLETE 7/7 y x-tpu 3R+1C (así lo reporta la API de cuota, igual que en BJ1).
- 🟡 kmap: el `ERROR` es status real de sesión devuelto por la API (confirmado en ronda 1 y retry ronda 2 de 6 targets), no fallo de lectura; persistente. Solo desintel QUEUED. No tocado.

## Tabla por cuenta (BK1, 17:10–17:19 MST)
| cuenta | W cpu/cpu2/gpu/tpu | X cpu/cpu2/gpu/tpu | kmap | GPU used/res | TPU used/res |
|---|---|---|---|---|---|
| desintel | C/C/Q/C | R/C/Q/R | QUEUED | 0s/0s | 0s/0s |
| descargaintelectual | C/C/Q/C | R/C/Q/Q | ERROR | 0s/0s | 0s/0s |
| felipeoctavi0 | C/C/Q/C | C/R/Q/R | ERROR | 0s/0s | 0s/0s |
| eduardolicatero | C/C/Q/C | R/Q/Q/R | ERROR | 0s/0s | 0s/0s |
| miguelmartinez119 | C/C/Q/C | C/Q/Q/Q | ERROR | 0s/0s | 0s/0s |
| pabloalboreda | C/C/Q/C | R/C/Q/Q | ERROR | 0s/0s | 0s/0s |
| descargaintelectual7 | C/C/Q/C | R/Q/Q/C | ERROR | 0s/0s | 0s/0s |

(C=COMPLETE, R=RUNNING, Q=QUEUED. Cuota refresh 2026-12-19 en las 7.)

- Evidencia: `bk1-censo.py`, `bk1-censo.log` (START 17:10:35 MST, RESUMEN_RONDA 1/2, CUOTA/TABLA por cuenta, `DIFF_VS_BJ1` 3 cambios, `CENSO_BK1_DONE 547.9 s`, END 17:19:44 MST rc=0), `bk1-censo.json` (`diff_vs_bj1` 3 cambios, quota_ok 7/7, resumen w 21C+7Q / x 9R+13Q+6C), conteos locales 17:10:18 y 17:19:49 MST, `pgrep` exacto 17:20:03 MST.
- Relevo: sin acción BK1 pendiente. BK2/vigilante: 6 COMPLETE X sin marker con `.espera-descarga` y descarga en curso; próximos COMPLETE entre los 9 RUNNING X; w/x-gpu QUEUED con cuota GPU 0 = T4 sin ceder; kmap 6 ERROR solo lectura seguimiento.
