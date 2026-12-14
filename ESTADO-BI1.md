# ESTADO-BI1 VOICEBOX SOLO KAGGLE — censo W/X + cuota quemada + kmap solo lectura (2026-12-14 15:40–15:52 MST)

- Alcance: cero cómputo locales Rubén, solo esta VM/Kaggle API, cero push/cancel, cero audios no-Kaggle, kmap intacto (solo lectura, no tocado/cancelado), credenciales solo por ruta `~/.kaggle/testing-accounts.json` (nunca impresas), nada parado por BI1. No se tocó `ESTADO-BI.md` (mtime 15:37:53 MST, verificado antes y después).
- Método: `bh1-censo.py` adaptado a `bi1-censo.py` (diff vs `bh1-censo.json`, concurrencia 10 igual, `py_compile` OK con `~/.venv-kaggle/bin/python`). START 15:40:21 MST, ronda 1 targets=70 (56 W/X + 7 kmap + 7 cuota), ronda 2 retry 6 kmap ERROR, `CENSO_BI1_DONE 720.0 s`, END 15:52:23 MST rc=0. Lecturas repartidas 15:40–15:52 MST, no foto instantánea (~63–229 s por llamada, egress lento). Evidencia `bi1-censo.log` + `bi1-censo.json` (ts_utc 2026-12-14T22:40:23Z).
- Conteo local solo lectura en `audios/continuo-kaggle/`:
  - ANTES 15:40 MST: wav=696, bytes_wav=755,304,414, RIFF/WAVE 696/696, markers `.descargado`=33, `.part`=0, `.espera-descarga`=3 (`descargaintelectual-voicebox-x-tpu`, `eduardolicatero-voicebox-x-cpu2`, `descargaintelectual7-voicebox-x-cpu2`). Idéntico al baseline BH cierre 15:35 en wav/bytes/RIFF/markers.
  - DESPUÉS 15:52 MST: wav=700, bytes_wav=757,093,120, RIFF/WAVE 700/700, markers=31, `.part`=0, `.espera-descarga`=1 (`descargaintelectual-voicebox-x-tpu`). +4 wav / +1,788,706 bytes y −2 markers durante la ventana: descarga/repush de otro actor (vigilante/BI2), BI1 no descargó nada.

## Resultado vs baseline BH cierre 15:35 MST (docs 0bab289)
| | Baseline BH cierre 15:35 | BI1 15:40–15:52 | Δ |
|---|---|---|---|
| W (28) | 21 COMPLETE + 7 QUEUED | **21 COMPLETE + 7 QUEUED** (w-gpu Q7/7) | 0 |
| X (28) | 15 RUNNING + 11 QUEUED + 2 COMPLETE | **14 RUNNING + 12 QUEUED + 2 COMPLETE** | −1R, +1Q, 0C |
| W+X (56) | 23C + 15R + 18Q | **23C + 14R + 19Q** | −1R, +1Q |
| kmap solo lectura (7) | 1 QUEUED + 6 ERROR | **1 QUEUED (desintel) + 6 ERROR** | 0 |
| Cuota quemada GPU/TPU | used=0s reserved=0s 7/7, refresh 2026-12-19 | **used=0s reserved=0s 7/7, refresh 2026-12-19** | 0 |
| wav/bytes/RIFF/markers/.part | 696 / 755,304,414 / 696 / 33 / 0 | **700 / 757,093,120 / 700 / 31 / 0** (después) | +4 / +1,788,706 / +4 / −2 / 0 |

- 🟢 **Novedad real vs BH cierre: SÍ.** Los 2 COMPLETE X cambiaron de slug: en BH cierre eran eduardolicatero x-cpu2 y descargaintelectual7 x-cpu2 (BH2 barrido 2); en BI1 son **descargaintelectual x-tpu y miguelmartinez119 x-tpu** (ambos RUNNING→COMPLETE, nuevos sin marker al cierre BI1; `descargaintelectual-voicebox-x-tpu` con `.espera-descarga`). Además eduardolicatero x-cpu QUEUED→RUNNING, y eduardolicatero x-cpu2 + descargaintelectual7 x-cpu2 COMPLETE→QUEUED (oleada nueva tras descarga/repush). Neto −1R +1Q. Sin cambios W, kmap ni cuota.
- `DIFF_VS_BH1` slug a slug vs censo BH1 (8 cambios): descargaintelectual x-tpu R→COMPLETE, eduardolicatero x-cpu Q→R, eduardolicatero x-cpu2 R→Q, eduardolicatero x-tpu Q→R, miguelmartinez119 x-cpu2 COMPLETE→Q, miguelmartinez119 x-tpu R→COMPLETE, pabloalboreda x-tpu COMPLETE→Q, descargaintelectual7 x-cpu2 R→Q. De esos, eduardolicatero x-tpu Q→R y los repush miguelmartinez119 x-cpu2 / pabloalboreda x-tpu ya estaban en BH cierre; los otros 5 son la novedad vs BH cierre listada arriba.
- Desglose X por tipo BI1: x-cpu 7R, x-cpu2 4R+3Q, x-gpu 7Q, x-tpu 3R+2Q+2C. Desglose W: w-cpu 7C, w-cpu2 7C, w-gpu 7Q, w-tpu 7C.
- 🔥 **Cuota quemada 7/7: GPU used=0s reserved=0s (total 21600s = 6 h), TPU used=0s reserved=0s (total 72000s = 20 h), refresh 2026-12-19T00:00:00.000Z, quota_ok 7/7.** w-gpu y x-gpu QUEUED en las 7 cuentas: Kaggle sigue sin ceder T4; la cuota GPU no quema porque nunca arranca. TPU tampoco quema pese a w-tpu COMPLETE 7/7 y x-tpu 3R+2C (así lo reporta la API de cuota, igual que en BH1).
- 🟡 kmap: el `ERROR` es status real de sesión devuelto por la API (confirmado en ronda 1 y retry ronda 2 de 6 targets), no fallo de lectura; persistente en BD1–BH1 y BI1. Solo desintel QUEUED. No tocado.

## Tabla por cuenta (BI1, 15:40–15:52 MST)
| cuenta | W cpu/cpu2/gpu/tpu | X cpu/cpu2/gpu/tpu | kmap | GPU used/res | TPU used/res |
|---|---|---|---|---|---|
| desintel | C/C/Q/C | R/R/Q/R | QUEUED | 0s/0s | 0s/0s |
| descargaintelectual | C/C/Q/C | R/R/Q/C | ERROR | 0s/0s | 0s/0s |
| felipeoctavi0 | C/C/Q/C | R/R/Q/Q | ERROR | 0s/0s | 0s/0s |
| eduardolicatero | C/C/Q/C | R/Q/Q/R | ERROR | 0s/0s | 0s/0s |
| miguelmartinez119 | C/C/Q/C | R/Q/Q/C | ERROR | 0s/0s | 0s/0s |
| pabloalboreda | C/C/Q/C | R/R/Q/Q | ERROR | 0s/0s | 0s/0s |
| descargaintelectual7 | C/C/Q/C | R/Q/Q/R | ERROR | 0s/0s | 0s/0s |

(C=COMPLETE, R=RUNNING, Q=QUEUED. Cuota refresh 2026-12-19 en las 7.)

- Evidencia: `bi1-censo.py`, `bi1-censo.log` (START 15:40:21 MST, RESUMEN_RONDA 1/2, CUOTA/TABLA por cuenta, `DIFF_VS_BH1` 8 cambios, `CENSO_BI1_DONE 720.0 s`, END 15:52:23 MST rc=0), `bi1-censo.json` (`diff_vs_bh1` 8 cambios, quota_ok 7/7, resumen w 21C+7Q / x 14R+12Q+2C).
- Relevo: sin acción BI1 pendiente. BI2/vigilante: 2 COMPLETE X nuevos (descargaintelectual x-tpu con `.espera-descarga`, miguelmartinez119 x-tpu); próximos COMPLETE entre los 14 RUNNING X; w/x-gpu QUEUED con cuota GPU 0 = T4 sin ceder; kmap 6 ERROR solo lectura seguimiento.
