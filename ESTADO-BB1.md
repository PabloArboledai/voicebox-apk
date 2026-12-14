# ESTADO-BB1 VOICEBOX SOLO KAGGLE — censo W/X + cuota quemada + kmap solo lectura (2026-12-14 10:15–10:22 MST)

- Alcance: cero cómputo locales Rubén, solo Kaggle API, cero push/cancel, cero audios no-Kaggle, kmap intacto (solo lectura, no tocado/cancelado), credenciales solo por ruta `~/.kaggle/testing-accounts.json` (nunca impresas), nada parado por BB1.
- Método: `censo-ay1.py` adaptado a `bb1-censo.py` (diff vs `censo-ay1.json`, concurrencia 10, `py_compile` OK con `~/.venv-kaggle/bin/python`), lanzado 10:16:57 MST. Ronda 1 targets=70 (56 W/X + 7 kmap + 7 cuota), ronda 2 retry 6 (kmap ERROR). `CENSO_BB1_DONE 321.2 s`, fin 10:22:22 MST, evidencia `bb1-censo.log` + `bb1-censo.json` (ts 2026-12-14T17:17:00Z).
- Loops: vigilante pid1963 y repush pid1965 vivos únicos verificados 10:16, 10:20 y 10:22 MST (elapsed 39:32 a las 10:22), no tocados.
- Conteo local solo lectura 10:22 MST: wav=570, bytes_wav=626,497,286, markers `.descargado`=34, `.part`=0 en `audios/continuo-kaggle/` — idéntico al baseline BB inicio 10:15 / AY cierre 10:14 (RIFF 570/570 según baseline).

## Resultado vs baseline AY cierre 10:14 / BB inicio 10:15 MST y vs AY1 (09:41 MST)
| | Baseline AY/BB | BB1 10:16–10:22 | Δ vs baseline |
|---|---|---|---|
| W (28) | 21 COMPLETE + 7 QUEUED (w-gpu Q7/7) | **21 COMPLETE + 7 QUEUED** (w-gpu Q7/7) | 0 |
| X (28) | 15 RUNNING + 9 QUEUED + 4 COMPLETE | **14 RUNNING + 10 QUEUED + 4 COMPLETE** | −1R +1Q, C igual en número |
| W+X (56) | 25C + 15R + 16Q | **25C + 14R + 17Q** | −1R +1Q |
| kmap solo lectura (7) | 1 QUEUED (desintel) + 6 ERROR | **1 QUEUED (desintel) + 6 ERROR** | 0 |
| Cuota quemada GPU/TPU | used=0s reserved=0s 7/7, refresh 2026-12-19 | **used=0s reserved=0s 7/7, refresh 2026-12-19** | 0 |
| wav/bytes/markers/.part | 570 / 626,497,286 / 34 / 0 | **570 / 626,497,286 / 34 / 0** | 0 |

- 🟢 **Novedad real vs baseline: SÍ, 1 COMPLETE X nuevo sin descargar, compensado en el agregado por 1 repush a QUEUED** (por eso C queda 4 y el neto es −1R +1Q):
  - `descargaintelectual7 voicebox-x-cpu RUNNING→COMPLETE`: RUNNING en barrido AY2 #3 (10:06–10:13 MST, `ay2-download-3.json`), COMPLETE en BB1; destino `audios/continuo-kaggle/descargaintelectual7-voicebox-x-cpu/` vacío, sin marker, wav sigue 570 a las 10:22 MST. Pendiente de descarga BB2/vigilante (BB1 solo lectura, no descarga).
  - `descargaintelectual voicebox-x-cpu COMPLETE-descargado (SKIP marker en barrido AY2 #3)→QUEUED`: REPUSH2 10:08 MST ya documentado en AY2 (push v4 POST QUEUED); en BB1 ya se lee QUEUED.
  - Desglose X por tipo BB1: x-cpu 3R+2Q+2C (barrido AY2 #3: 4R+1Q+2C), x-cpu2 6R+1Q, x-tpu 5R+2C, x-gpu 7Q — el único cambio de desglose vs barrido #3 es x-cpu.
- 🟠 Diff slug a slug vs AY1 (`DIFF_VS_AY1`, 7 cambios, kmap y cuota sin cambios): 4 COMPLETE X (`desintel x-tpu`, `felipeoctavi0 x-tpu`, `pabloalboreda x-cpu`, `descargaintelectual7 x-cpu`, todos RUNNING→COMPLETE) + 3 de repush (`descargaintelectual x-cpu RUNNING→QUEUED`, `descargaintelectual x-cpu2 COMPLETE→RUNNING`, `felipeoctavi0 x-cpu2 COMPLETE→QUEUED`). De ellos, los 3 primeros COMPLETE y los repush ya estaban contabilizados en el cierre AY; el único posterior al baseline es `descargaintelectual7 x-cpu` (ver arriba).
- 🔥 **Cuota quemada 7/7: GPU used=0s reserved=0s (total 21600s = 6 h), TPU used=0s reserved=0s (total 72000s = 20 h), refresh 2026-12-19T00:00:00.000Z, quota_ok 7/7.** w-gpu y x-gpu QUEUED en las 7 cuentas: Kaggle sigue sin ceder T4; la cuota GPU no quema porque nunca arranca. TPU tampoco quema pese a w-tpu COMPLETE 7/7 y x-tpu 5R+2C (así lo reporta la API de cuota, igual que en AY1).
- 🟡 kmap: el `ERROR` es status real de sesión devuelto por la API (confirmado en ronda 1 y retry ronda 2 de 6 targets), no fallo de lectura; persistente en AY1 y BB1. Solo desintel QUEUED. No tocado.

## Tabla por cuenta (BB1, 10:16–10:22 MST)
| cuenta | W cpu/cpu2/gpu/tpu | X cpu/cpu2/gpu/tpu | kmap | GPU used/res | TPU used/res |
|---|---|---|---|---|---|
| desintel | C/C/Q/C | Q/R/Q/**C** | QUEUED | 0s/0s | 0s/0s |
| descargaintelectual | C/C/Q/C | Q/R/Q/R | ERROR | 0s/0s | 0s/0s |
| felipeoctavi0 | C/C/Q/C | R/Q/Q/**C** | ERROR | 0s/0s | 0s/0s |
| eduardolicatero | C/C/Q/C | R/R/Q/R | ERROR | 0s/0s | 0s/0s |
| miguelmartinez119 | C/C/Q/C | R/R/Q/R | ERROR | 0s/0s | 0s/0s |
| pabloalboreda | C/C/Q/C | **C**/R/Q/R | ERROR | 0s/0s | 0s/0s |
| descargaintelectual7 | C/C/Q/C | **C**/R/Q/R | ERROR | 0s/0s | 0s/0s |

(C=COMPLETE, R=RUNNING, Q=QUEUED; `data={}` = QUEUED, enum omitido por SDK. Cuota refresh 2026-12-19 en las 7. COMPLETE X en negrita: desintel x-tpu, felipeoctavi0 x-tpu, pabloalboreda x-cpu con marker; descargaintelectual7 x-cpu nuevo sin marker.)

- Evidencia: `bb1-censo.py`, `bb1-censo.log` (START 10:16:57 MST, RONDA 1 targets=70, RONDA 2 targets=6, RESUMEN_RONDA 1/2, CUOTA/TABLA por cuenta, `DIFF_VS_AY1` 7 cambios, `CENSO_BB1_DONE 321.2 s`, END 10:22:22 MST), `bb1-censo.json` (`diff_vs_censo_ay1` 7 cambios, quota_ok 7/7, resumen w 21C+7Q / x 14R+10Q+4C).
- Relevo: sin acción BB1 pendiente. Vigilar (BB2/vigilante): descargar `descargaintelectual7/voicebox-x-cpu` COMPLETE sin marker (destino vacío) antes de que repush lo consuma; próximos COMPLETE entre los 14 RUNNING X; w/x-gpu QUEUED con cuota GPU 0 = T4 sin ceder; kmap 6 ERROR solo lectura seguimiento.
