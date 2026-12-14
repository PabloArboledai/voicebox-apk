# ESTADO-BC1 VOICEBOX SOLO KAGGLE — censo W/X + cuota quemada + kmap solo lectura (2026-12-14 10:56–11:05 MST)

- Alcance: cero cómputo locales Rubén, solo Kaggle API, cero push/cancel, cero audios no-Kaggle, kmap intacto (solo lectura, no tocado/cancelado), credenciales solo por ruta `~/.kaggle/testing-accounts.json` (nunca impresas), nada parado por BC1.
- Método: `bb1-censo.py` adaptado a `bc1-censo.py` (diff vs `bb1-censo.json`, concurrencia 10, `py_compile` OK con `~/.venv-kaggle/bin/python`). Lanzado 10:57:50 MST (ronda 1 targets=70 = 56 W/X + 7 kmap + 7 cuota); el exec cortó a los 180 s con parcial incremental guardado, reanudado 11:02:03 MST desde ese parcial (ronda 1 targets=25 faltantes/ERROR, ronda 2 retry 6 kmap ERROR), `CENSO_BC1_DONE 175.2 s` (tramo reanudado), rc=0, fin 11:05:01 MST. Lecturas repartidas 10:57–11:05 MST, no foto instantánea. Evidencia `bc1-censo.log` + `bc1-censo.json` (ts_utc 2026-12-14T17:57:53Z).
- Loops: vigilante pid1963 y repush pid1965 vivos únicos verificados 10:57, 11:01 y 11:05 MST (elapsed 01:22 a las 11:05), no tocados.
- Conteo local solo lectura 10:57 y 11:05 MST: wav=606, bytes_wav=664,642,278, RIFF/WAVE 606/606, markers `.descargado`=32, `.part`=0, `.espera-descarga`=0 en `audios/continuo-kaggle/` — idéntico al baseline BB cierre 10:55. Único marker X: `felipeoctavi0-voicebox-x-tpu`.

## Resultado vs baseline BB cierre 10:55 MST
| | Baseline BB cierre 10:55 | BC1 10:57–11:05 | Δ |
|---|---|---|---|
| W (28) | 21 COMPLETE + 7 QUEUED (w-gpu Q7/7) | **21 COMPLETE + 7 QUEUED** (w-gpu Q7/7) | 0 |
| X (28) | 13 RUNNING + 14 QUEUED + 1 COMPLETE | **12 RUNNING + 14 QUEUED + 2 COMPLETE** | −1R +1C |
| W+X (56) | 22C + 13R + 21Q | **23C + 12R + 21Q** | −1R +1C |
| kmap solo lectura (7) | 1 QUEUED (desintel) + 6 ERROR | **1 QUEUED (desintel) + 6 ERROR** | 0 |
| Cuota quemada GPU/TPU | used=0s reserved=0s 7/7, refresh 2026-12-19 | **used=0s reserved=0s 7/7, refresh 2026-12-19** | 0 |
| wav/bytes/RIFF/markers/.part/.espera | 606 / 664,642,278 / 606 / 32 / 0 / 0 | **606 / 664,642,278 / 606 / 32 / 0 / 0** | 0 |

- 🟢 **Novedad real vs baseline: SÍ, 1 COMPLETE X nuevo sin descargar**: `eduardolicatero/voicebox-x-cpu` RUNNING en barrido BB2 #4 (10:52–10:54 MST, `bb2-download-4.json`) → COMPLETE en BC1; destino `audios/continuo-kaggle/eduardolicatero-voicebox-x-cpu/` con 0 wav y sin marker a las 11:05 MST, wav sigue 606. Pendiente de descarga BC2/vigilante antes de que repush lo consuma (BC1 solo lectura, no descarga). El otro COMPLETE X es `felipeoctavi0/voicebox-x-tpu` ya conocido, con marker y 18 wav en destino.
- Desglose X por tipo BC1: x-cpu 2R+4Q+1C (BB2 #4: 3R+4Q), x-cpu2 6R+1Q, x-tpu 4R+2Q+1C, x-gpu 7Q — el único cambio de desglose vs BB2 #4 es x-cpu (−1R +1C).
- 🟠 Diff slug a slug vs BB1 (`DIFF_VS_BB1`, 5 cambios, kmap y cuota sin cambios): `desintel x-tpu COMPLETE→QUEUED`, `pabloalboreda x-cpu COMPLETE→QUEUED`, `descargaintelectual7 x-cpu COMPLETE→QUEUED` (REPUSH3 10:30 ya contabilizado en BB), `eduardolicatero x-tpu RUNNING→QUEUED` (descargado BB2 + REPUSH4 10:51, ya en BB) y `eduardolicatero x-cpu RUNNING→COMPLETE` (único posterior al baseline, ver arriba).
- 🔥 **Cuota quemada 7/7: GPU used=0s reserved=0s (total 21600s = 6 h), TPU used=0s reserved=0s (total 72000s = 20 h), refresh 2026-12-19T00:00:00.000Z, quota_ok 7/7.** w-gpu y x-gpu QUEUED en las 7 cuentas: Kaggle sigue sin ceder T4; la cuota GPU no quema porque nunca arranca. TPU tampoco quema pese a w-tpu COMPLETE 7/7 y x-tpu 4R+1C (así lo reporta la API de cuota, igual que en BB1).
- 🟡 kmap: el `ERROR` es status real de sesión devuelto por la API (confirmado en ronda 1 y retry ronda 2 de 6 targets), no fallo de lectura; persistente en BB1 y BC1. Solo desintel QUEUED. No tocado.

## Tabla por cuenta (BC1, 10:57–11:05 MST)
| cuenta | W cpu/cpu2/gpu/tpu | X cpu/cpu2/gpu/tpu | kmap | GPU used/res | TPU used/res |
|---|---|---|---|---|---|
| desintel | C/C/Q/C | Q/R/Q/Q | QUEUED | 0s/0s | 0s/0s |
| descargaintelectual | C/C/Q/C | Q/R/Q/R | ERROR | 0s/0s | 0s/0s |
| felipeoctavi0 | C/C/Q/C | R/Q/Q/**C** | ERROR | 0s/0s | 0s/0s |
| eduardolicatero | C/C/Q/C | **C**/R/Q/Q | ERROR | 0s/0s | 0s/0s |
| miguelmartinez119 | C/C/Q/C | R/R/Q/R | ERROR | 0s/0s | 0s/0s |
| pabloalboreda | C/C/Q/C | Q/R/Q/R | ERROR | 0s/0s | 0s/0s |
| descargaintelectual7 | C/C/Q/C | Q/R/Q/R | ERROR | 0s/0s | 0s/0s |

(C=COMPLETE, R=RUNNING, Q=QUEUED; `data={}` = QUEUED, enum omitido por SDK. Cuota refresh 2026-12-19 en las 7. COMPLETE X en negrita: felipeoctavi0 x-tpu con marker; eduardolicatero x-cpu nuevo sin marker ni wav.)

- Evidencia: `bc1-censo.py`, `bc1-censo.log` (START 10:57:50 MST, corte exec 180 s, RESUME 11:02:03 MST, RESUMEN_RONDA 1/2, CUOTA/TABLA por cuenta, `DIFF_VS_BB1` 5 cambios, `CENSO_BC1_DONE`, END 11:05:01 MST rc=0), `bc1-censo.json` (`diff_vs_bb1` 5 cambios, quota_ok 7/7, resumen w 21C+7Q / x 12R+14Q+2C).
- Relevo: sin acción BC1 pendiente. Vigilar (BC2/vigilante): descargar `eduardolicatero/voicebox-x-cpu` COMPLETE sin marker (destino 0 wav) antes de que repush lo consuma; próximos COMPLETE entre los 12 RUNNING X; w/x-gpu QUEUED con cuota GPU 0 = T4 sin ceder; kmap 6 ERROR solo lectura seguimiento.
- Postdata 11:06–11:08 MST (posterior al censo, descarga ajena BC2/vigilante en curso, BC1 no tocó nada): `eduardolicatero-voicebox-x-cpu/` pasó de 0 wav a 12 wav a las 11:08:15 MST aún sin marker; total transitorio wav=618, bytes_wav=675,696,916, markers=32, .part=0, .espera-descarga=0. No contar como descargado hasta marker + RIFF final de quien descarga.
