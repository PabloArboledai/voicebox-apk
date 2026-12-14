# ESTADO-BH1 VOICEBOX SOLO KAGGLE — censo W/X + cuota quemada + kmap solo lectura (2026-12-14 14:57–15:06 MST)

- Alcance: cero cómputo locales Rubén, solo esta VM/Kaggle API, cero push/cancel, cero audios no-Kaggle, kmap intacto (solo lectura, no tocado/cancelado), credenciales solo por ruta `~/.kaggle/testing-accounts.json` (nunca impresas), nada parado por BH1. No se tocó `ESTADO-BH.md` (mtime 14:56:55 MST).
- Método: `bg1-censo.py` adaptado a `bh1-censo.py` (diff vs `bg1-censo.json`, concurrencia 10 igual, `py_compile` OK con `~/.venv-kaggle/bin/python`). START 14:57:53 MST, ronda 1 targets=70 (56 W/X + 7 kmap + 7 cuota), ronda 2 retry 6 kmap ERROR, `CENSO_BH1_DONE 485.7 s`, END 15:06:01 MST rc=0. Lecturas repartidas 14:57–15:06 MST, no foto instantánea (~18–83 s por llamada). Evidencia `bh1-censo.log` + `bh1-censo.json` (ts_utc 2026-12-14T21:57:55Z).
- Conteo local solo lectura en `audios/continuo-kaggle/`:
  - ANTES 14:57 MST: wav=626, bytes_wav=684,862,834, RIFF/WAVE 626/626, markers `.descargado`=31, `.part`=0, `.espera-descarga`=1 (`pabloalboreda-voicebox-x-tpu/`). Ya difería del baseline BG cierre 14:52 (624 / 684,045,852 / 31 / 0): +2 wav, +816,982 bytes, +1 espera, preexistente a BH1.
  - DESPUÉS 15:06 MST: wav=636, bytes_wav=693,195,312, RIFF/WAVE 636/636, markers=31, `.part`=0, `.espera-descarga`=1 (misma). +10 wav / +8,332,478 bytes durante la ventana del censo, sin marker nuevo: descarga en curso de otro actor (vigilante/BH2), BH1 no descargó nada. `pabloalboreda-voicebox-x-tpu/` quedó con 13 wav, sin `.descargado`, con `.espera-descarga`.

## Resultado vs baseline BG cierre 14:52 MST (BG1 14:09–14:21, BG2 barrido 4 14:46–14:47)
| | Baseline BG cierre 14:52 | BH1 14:57–15:06 | Δ |
|---|---|---|---|
| W (28) | 21 COMPLETE + 7 QUEUED | **21 COMPLETE + 7 QUEUED** (w-gpu Q7/7) | 0 |
| X (28) | 14 RUNNING + 14 QUEUED + 0 COMPLETE | **16 RUNNING + 10 QUEUED + 2 COMPLETE** | +2R, −4Q, +2C |
| W+X (56) | 21C + 14R + 21Q | **23C + 16R + 17Q** | +2C, +2R, −4Q |
| kmap solo lectura (7) | 1 QUEUED + 6 ERROR | **1 QUEUED (desintel) + 6 ERROR** | 0 |
| Cuota quemada GPU/TPU | used=0s reserved=0s 7/7, refresh 2026-12-19 | **used=0s reserved=0s 7/7, refresh 2026-12-19** | 0 |
| wav/bytes/RIFF/markers/.part/.espera | 624 / 684,045,852 / 624 / 31 / 0 / 0 | **636 / 693,195,312 / 636 / 31 / 0 / 1** (después) | +12 / +9,149,460 / +12 / 0 / 0 / +1 |

- 🟢 **Novedad real vs BG: SÍ.** `DIFF_VS_BG1` slug a slug (7 cambios): desintel x-tpu Q→R, descargaintelectual x-cpu Q→R, felipeoctavi0 x-cpu2 Q→R, miguelmartinez119 x-cpu2 R→COMPLETE, pabloalboreda x-cpu Q→R, pabloalboreda x-tpu R→COMPLETE, descargaintelectual7 x-cpu Q→R. De esos, felipeoctavi0 x-cpu2 Q→R ya era el cambio conocido de BG2 barrido 4 (X 13R→14R); los otros **6 son novedad vs BG cierre**: 2 COMPLETE X nuevos (miguelmartinez119 x-cpu2, pabloalboreda x-tpu) y 4 QUEUED→RUNNING. Sin cambios W, kmap ni cuota.
- Desglose X por tipo BH1: x-cpu 6R+1Q, x-cpu2 6R+1C, x-gpu 7Q, x-tpu 4R+2Q+1C. Desglose W: w-cpu 7C, w-cpu2 7C, w-gpu 7Q, w-tpu 7C.
- 🔥 **Cuota quemada 7/7: GPU used=0s reserved=0s (total 21600s = 6 h), TPU used=0s reserved=0s (total 72000s = 20 h), refresh 2026-12-19T00:00:00.000Z, quota_ok 7/7.** w-gpu y x-gpu QUEUED en las 7 cuentas: Kaggle sigue sin ceder T4; la cuota GPU no quema porque nunca arranca. TPU tampoco quema pese a w-tpu COMPLETE 7/7 y x-tpu 4R+1C (así lo reporta la API de cuota, igual que en BG1).
- 🟡 kmap: el `ERROR` es status real de sesión devuelto por la API (confirmado en ronda 1 y retry ronda 2 de 6 targets), no fallo de lectura; persistente en BD1, BE1, BF1, BG1 y BH1. Solo desintel QUEUED. No tocado.

## Tabla por cuenta (BH1, 14:57–15:06 MST)
| cuenta | W cpu/cpu2/gpu/tpu | X cpu/cpu2/gpu/tpu | kmap | GPU used/res | TPU used/res |
|---|---|---|---|---|---|
| desintel | C/C/Q/C | R/R/Q/R | QUEUED | 0s/0s | 0s/0s |
| descargaintelectual | C/C/Q/C | R/R/Q/R | ERROR | 0s/0s | 0s/0s |
| felipeoctavi0 | C/C/Q/C | R/R/Q/Q | ERROR | 0s/0s | 0s/0s |
| eduardolicatero | C/C/Q/C | Q/R/Q/Q | ERROR | 0s/0s | 0s/0s |
| miguelmartinez119 | C/C/Q/C | R/C/Q/R | ERROR | 0s/0s | 0s/0s |
| pabloalboreda | C/C/Q/C | R/R/Q/C | ERROR | 0s/0s | 0s/0s |
| descargaintelectual7 | C/C/Q/C | R/R/Q/R | ERROR | 0s/0s | 0s/0s |

(C=COMPLETE, R=RUNNING, Q=QUEUED. Cuota refresh 2026-12-19 en las 7.)

- Evidencia: `bh1-censo.py`, `bh1-censo.log` (START 14:57:53 MST, RESUMEN_RONDA 1/2, CUOTA/TABLA por cuenta, `DIFF_VS_BG1` 7 cambios, `CENSO_BH1_DONE 485.7 s`, END 15:06:01 MST rc=0), `bh1-censo.json` (`diff_vs_bg1` 7 cambios, quota_ok 7/7, resumen w 21C+7Q / x 16R+10Q+2C).
- Relevo: sin acción BH1 pendiente. BH2/vigilante: 2 COMPLETE X nuevos sin marker (miguelmartinez119 x-cpu2, pabloalboreda x-tpu — este último con 13 wav parciales y `.espera-descarga` al cierre BH1); próximos COMPLETE entre los 16 RUNNING X; w/x-gpu QUEUED con cuota GPU 0 = T4 sin ceder; kmap 6 ERROR solo lectura seguimiento.
