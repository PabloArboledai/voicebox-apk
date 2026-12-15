# ESTADO-BJ1 VOICEBOX SOLO KAGGLE — censo W/X + cuota quemada + kmap solo lectura (2026-12-14 16:24–16:39 MST)

- Alcance: cero cómputo locales Rubén, solo esta VM/Kaggle API, cero push/cancel, cero audios no-Kaggle, kmap intacto (solo lectura, no tocado/cancelado), credenciales solo por ruta `~/.kaggle/testing-accounts.json` (nunca impresas), nada parado por BJ1. No se tocó `ESTADO-BJ.md` (mtime 2026-12-14 23:24:10 UTC = 16:24:10 MST, verificado antes y después).
- Método: `bi1-censo.py` adaptado a `bj1-censo.py` (diff vs `bi1-censo.json`, concurrencia 10 igual, `py_compile` OK con `~/.venv-kaggle/bin/python`). START 16:24:42 MST, ronda 1 targets=70 (56 W/X + 7 kmap + 7 cuota), ronda 2 retry 6 kmap ERROR, `CENSO_BJ1_DONE 893.6 s`, END 16:39:37 MST rc=0. Lecturas repartidas 16:24–16:39 MST, no foto instantánea (~76–146 s por llamada, egress lento). Evidencia `bj1-censo.log` + `bj1-censo.json` (ts_utc 2026-12-14T23:24:43Z).
- Conteo local solo lectura en `audios/continuo-kaggle/`:
  - ANTES 16:24 MST: wav=734, bytes_wav=794,690,756, RIFF/WAVE 734/734, markers `.descargado`=31, `.part`=0, `.espera-descarga`=0. Idéntico al inicio BJ verificado (baseline BI cierre 16:14: wav=732, bytes=793,776,556, markers31).
  - DESPUÉS 16:39 MST: wav=742, bytes_wav=801,966,434, RIFF/WAVE 742/742, markers=31, `.part`=0, `.espera-descarga`=2 (`descargaintelectual-voicebox-x-cpu2`, `pabloalboreda-voicebox-x-cpu2`). +8 wav / +7,275,678 bytes durante la ventana: descarga/repush de otro actor (vigilante/BJ2), BJ1 no descargó nada.

## Resultado vs baseline BI cierre 16:14 MST (docs 03367c8)
| | Baseline BI cierre 16:14 | BJ1 16:24–16:39 | Δ |
|---|---|---|---|
| W (28) | 21 COMPLETE + 7 QUEUED | **21 COMPLETE + 7 QUEUED** (w-gpu Q7/7) | 0 |
| X (28) | 14 RUNNING + 12 QUEUED + 2 COMPLETE | **12 RUNNING + 13 QUEUED + 3 COMPLETE** | −2R, +1Q, +1C |
| W+X (56) | 23C + 14R + 19Q | **24C + 12R + 20Q** | +1C, −2R, +1Q |
| kmap solo lectura (7) | 1 QUEUED + 6 ERROR | **1 QUEUED (desintel) + 6 ERROR** | 0 |
| Cuota quemada GPU/TPU | used=0s reserved=0s 7/7, refresh 2026-12-19 | **used=0s reserved=0s 7/7, refresh 2026-12-19** | 0 |
| wav/bytes/RIFF/markers/.part | 732 / 793,776,556 / 732 / 31 / 0 | **742 / 801,966,434 / 742 / 31 / 0** (después) | +10 / +8,189,878 / +10 / 0 / 0 |

- 🟢 **Novedad real vs BI cierre: SÍ.** Los COMPLETE X cambiaron de slug y subieron de 2 a 3: en BI cierre eran descargaintelectual x-tpu y miguelmartinez119 x-tpu; en BJ1 son **descargaintelectual x-cpu2, pabloalboreda x-cpu2 y descargaintelectual7 x-tpu** (los 3 RUNNING→COMPLETE). Además felipeoctavi0 x-tpu QUEUED→RUNNING, y descargaintelectual x-tpu + miguelmartinez119 x-tpu COMPLETE→QUEUED (oleada nueva tras descarga/repush). Neto −2R +1Q +1C. Sin cambios W, kmap ni cuota.
- Estado de descarga de los 3 COMPLETE nuevos al cierre BJ1 (16:39 MST, solo lectura): descargaintelectual x-cpu2 y pabloalboreda x-cpu2 con `.espera-descarga` (sin marker `.descargado`); descargaintelectual7 x-tpu sin `.espera-descarga` ni marker y 0 wav en su carpeta — pendiente de descarga por BJ2/vigilante.
- `DIFF_VS_BI1` slug a slug vs censo BI1 (6 cambios): descargaintelectual x-cpu2 R→COMPLETE, descargaintelectual x-tpu COMPLETE→Q, felipeoctavi0 x-tpu Q→R, miguelmartinez119 x-tpu COMPLETE→Q, pabloalboreda x-cpu2 R→COMPLETE, descargaintelectual7 x-tpu R→COMPLETE. Los 6 son la novedad vs BI cierre listada arriba (BI1 y BI cierre coincidían en X14R+12Q+2C con los mismos slugs COMPLETE).
- Desglose X por tipo BJ1: x-cpu 7R, x-cpu2 2R+3Q+2C, x-gpu 7Q, x-tpu 3R+3Q+1C. Desglose W: w-cpu 7C, w-cpu2 7C, w-gpu 7Q, w-tpu 7C.
- 🔥 **Cuota quemada 7/7: GPU used=0s reserved=0s (total 21600s = 6 h), TPU used=0s reserved=0s (total 72000s = 20 h), refresh 2026-12-19T00:00:00.000Z, quota_ok 7/7.** w-gpu y x-gpu QUEUED en las 7 cuentas: Kaggle sigue sin ceder T4; la cuota GPU no quema porque nunca arranca. TPU tampoco quema pese a w-tpu COMPLETE 7/7 y x-tpu 3R+1C (así lo reporta la API de cuota, igual que en BI1).
- 🟡 kmap: el `ERROR` es status real de sesión devuelto por la API (confirmado en ronda 1 y retry ronda 2 de 6 targets), no fallo de lectura; persistente en BD1–BI1 y BJ1. Solo desintel QUEUED. No tocado.

## Tabla por cuenta (BJ1, 16:24–16:39 MST)
| cuenta | W cpu/cpu2/gpu/tpu | X cpu/cpu2/gpu/tpu | kmap | GPU used/res | TPU used/res |
|---|---|---|---|---|---|
| desintel | C/C/Q/C | R/R/Q/R | QUEUED | 0s/0s | 0s/0s |
| descargaintelectual | C/C/Q/C | R/C/Q/Q | ERROR | 0s/0s | 0s/0s |
| felipeoctavi0 | C/C/Q/C | R/R/Q/R | ERROR | 0s/0s | 0s/0s |
| eduardolicatero | C/C/Q/C | R/Q/Q/R | ERROR | 0s/0s | 0s/0s |
| miguelmartinez119 | C/C/Q/C | R/Q/Q/Q | ERROR | 0s/0s | 0s/0s |
| pabloalboreda | C/C/Q/C | R/C/Q/Q | ERROR | 0s/0s | 0s/0s |
| descargaintelectual7 | C/C/Q/C | R/Q/Q/C | ERROR | 0s/0s | 0s/0s |

(C=COMPLETE, R=RUNNING, Q=QUEUED. Cuota refresh 2026-12-19 en las 7.)

- Evidencia: `bj1-censo.py`, `bj1-censo.log` (START 16:24:42 MST, RESUMEN_RONDA 1/2, CUOTA/TABLA por cuenta, `DIFF_VS_BI1` 6 cambios, `CENSO_BJ1_DONE 893.6 s`, END 16:39:37 MST rc=0), `bj1-censo.json` (`diff_vs_bi1` 6 cambios, quota_ok 7/7, resumen w 21C+7Q / x 12R+13Q+3C).
- Relevo: sin acción BJ1 pendiente. BJ2/vigilante: 3 COMPLETE X nuevos (descargaintelectual x-cpu2 y pabloalboreda x-cpu2 con `.espera-descarga`, descargaintelectual7 x-tpu sin espera ni marker, 0 wav); próximos COMPLETE entre los 12 RUNNING X; w/x-gpu QUEUED con cuota GPU 0 = T4 sin ceder; kmap 6 ERROR solo lectura seguimiento.
