# BV1 VOICEBOX SOLO KAGGLE — censo solo lectura (2026-12-15 02:51–03:04 MST, relevo BU)

- Alcance: cero cómputo en locales de Rubén (solo VM de orquestación + Kaggle API), cero push/cancel/descarga/parar nada, kmap intacto solo lectura (nunca tocado ni cancelado), credenciales solo por ruta `~/.kaggle/testing-accounts.json` (nunca impresas/valores). No push (lo hace coordinador BV).
- Método: `bu1-censo.py` adaptado a `bv1-censo.py` por sed (bu1→bv1/BV1, salida `bv1-censo.json`, diff vs `bu1-censo.json`/`diff_vs_bu1`, `CENSO_BV1_DONE`; grep verificó que el diff no apunta a sí mismo, `py_compile` OK con `~/.venv-kaggle/bin/python`), concurrencia 10. Corrida válida en background: START 02:51:21 MST, ronda 1 targets=70 (56 W/X + 7 kmap + 7 cuota), ronda 2 retry 7 (kmap ERROR), `CENSO_BV1_DONE 772.4 s`, END 03:04:18 MST rc=0, cero ProxyError. Lecturas repartidas 02:51–03:04 MST, no foto instantánea. Evidencia: `bv1-censo.log` + `bv1-censo.json` (`diff_vs_bu1` 4 cambios), `bv1-antes.txt`/`bv1-despues.txt`.
  - Intento1 descartado (evidencia guardada, no usado en cifras): 02:47:18 MST murió por timeout de dispatch del exec a mitad de ronda 1 (`bv1-censo-intento1.log/.json`); relanzado en background.
- Vigilante/repush únicos, sin duplicar ni parar nada (verificado antes 02:46 y después 03:04 MST): vigilante pid4714 `x-kaggle-vigilante.py`, repush pid4716 `bash x-repush-loop.sh`. BV1 no lanzó ni paró ninguno.
- Conteo local solo lectura en `audios/continuo-kaggle/`: ANTES 02:46 MST wav=840, bytes=912,947,296, RIFF/WAVE 840/840, `.part`=0, markers `.descargado`=32, `.espera-descarga`=1. DESPUÉS 03:04 MST wav/bytes/RIFF/.part idénticos (840/912,947,296/840/840/0), markers=31, espera=2 (`descargaintelectual7-voicebox-x-tpu/`, `miguelmartinez119-voicebox-x-cpu/`). BV1 no descargó nada: el cambio markers 32→31 / espera 1→2 es actividad BV2/vigilante/repush durante el censo (desintel x-cpu2 salió de espera y los 2 COMPLETE X nuevos entraron en espera).

## Resultado vs baseline BU (wav840, bytes912,947,296, RIFF840/840, markers31-32, espera1, X aprox 11R+16Q+1C [barrido3 X10R+16Q+2C], W21C+7Q, kmap 7 ERROR, cuota 0, docs HEAD 6a12601)
| | Baseline BU / BU1 | BV1 02:51–03:04 | Δ |
|---|---|---|---|
| W (28) | 21 COMPLETE + 7 QUEUED | **21 COMPLETE + 7 QUEUED** (w-gpu Q7/7) | 0 |
| X (28) | BU1: 1C + 11R + 16Q (barrido3 BU: 2C+10R+16Q) | **2 COMPLETE + 10 RUNNING + 16 QUEUED** | **+1C −1R vs BU1; 0 vs barrido3** |
| W+X (56) | 22C + 11R + 23Q | **23C + 10R + 23Q** | **+1C −1R** |
| kmap solo lectura (7) | 7 ERROR | **7 ERROR** | 0 |
| Cuota quemada GPU/TPU | used=0s reserved=0s 7/7, refresh 2026-12-19 | **used=0s reserved=0s 7/7, refresh 2026-12-19** | 0 |
| wav/bytes/RIFF/.part | 840 / 912,947,296 / 840/840 / 0 | **840 / 912,947,296 / 840/840 / 0** | 0 |
| markers/.espera | 32 / 1 (antes BV1) | **31 / 2** | **−1 / +1 (BV2/vigilante, durante BV1)** |

- 🟡 **Novedad vs BU1: SÍ Kaggle (2 COMPLETE X nuevos), NO audios nuevos todavía.** `DIFF_VS_BU1` slug a slug: 4 cambios, todos X. COMPLETE→QUEUED 1 (relanzado por repush): desintel x-cpu2. RUNNING→COMPLETE 2: miguelmartinez119 x-cpu, descargaintelectual7 x-tpu (ambos con `.espera-descarga`, descarga es BV2/vigilante). QUEUED→RUNNING 1: felipeoctavi0 x-tpu. Sin cambios W, kmap ni cuota; wav/bytes/RIFF/.part sin cambio.
- Desglose X por tipo BV1: x-cpu 1C+5R+1Q, x-cpu2 2R+5Q, x-gpu 7Q, x-tpu 1C+3R+3Q. Desglose W: w-cpu 7C, w-cpu2 7C, w-gpu 7Q, w-tpu 7C.
- 🔥 **Cuota quemada 7/7: GPU used=0s reserved=0s (total 21600s = 6 h), TPU used=0s reserved=0s (total 72000s = 20 h), refresh 2026-12-19T00:00:00.000Z, quota_ok 7/7.** w-gpu y x-gpu QUEUED en las 7 cuentas: Kaggle sigue sin ceder GPU. TPU tampoco quema pese a w-tpu COMPLETE 7/7 y x-tpu 1C+3R (así lo reporta la API de cuota, igual que en BU1).
- 🟡 kmap: el `ERROR` es status real de sesión devuelto por la API (confirmado en ronda 1 y retry ronda 2 de 7 targets), no fallo de lectura; sigue 7/7 ERROR, persistente. No tocado, no cancelado.

## Tabla por cuenta (BV1, 02:51–03:04 MST)
| cuenta | W cpu/cpu2/gpu/tpu | X cpu/cpu2/gpu/tpu | kmap | GPU used/res | TPU used/res |
|---|---|---|---|---|---|
| desintel | C/C/Q/C | Q/Q/Q/R | ERROR | 0s/0s | 0s/0s |
| descargaintelectual | C/C/Q/C | R/Q/Q/Q | ERROR | 0s/0s | 0s/0s |
| felipeoctavi0 | C/C/Q/C | R/R/Q/R | ERROR | 0s/0s | 0s/0s |
| eduardolicatero | C/C/Q/C | R/R/Q/R | ERROR | 0s/0s | 0s/0s |
| miguelmartinez119 | C/C/Q/C | **C**/Q/Q/Q | ERROR | 0s/0s | 0s/0s |
| pabloalboreda | C/C/Q/C | R/Q/Q/Q | ERROR | 0s/0s | 0s/0s |
| descargaintelectual7 | C/C/Q/C | R/Q/Q/**C** | ERROR | 0s/0s | 0s/0s |

(C=COMPLETE, R=RUNNING, Q=QUEUED. Cuota refresh 2026-12-19 en las 7; GPU total 21600s, TPU total 72000s por cuenta. Negrita = 2 COMPLETE X actuales, ambos en espera de descarga BV2.)

- Evidencia: `bv1-censo.py`, `bv1-censo.log` (START 02:51:21 MST, RESUMEN_RONDA 1/2, CUOTA/TABLA por cuenta, `DIFF_VS_BU1` 4 cambios, `CENSO_BV1_DONE 772.4 s`, END 03:04:18 MST rc=0), `bv1-censo.json` (`diff_vs_bu1` 4 cambios, quota_ok 7/7, resumen w 21C+7Q / x 2C+10R+16Q), `bv1-antes.txt`/`bv1-despues.txt`, intento descartado `bv1-censo-intento1.log/.json`, `ps` antes/después (pid4714/4716 únicos vivos).
- Relevo: sin acción BV1 pendiente. 2 COMPLETE X en espera (miguelmartinez119 x-cpu, descargaintelectual7 x-tpu) para BV2/vigilante; 10 RUNNING X en curso; 16 QUEUED X (7 x-gpu + 9 cpu/cpu2/tpu) esperando cupo; w/x-gpu QUEUED con cuota GPU 0 = GPU sin ceder; kmap 7 ERROR solo lectura seguimiento; wav840/markers31/espera2 al cierre BV1.
