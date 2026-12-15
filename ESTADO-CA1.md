# CA1 censo VOICEBOX SOLO KAGGLE — 06:28 MST Dec 15

**Novedad: 🟢 primer COMPLETE en X.** X pasa de 0C+17R+11Q (cierre BZ/baseline CA) a **1C+18R+9Q** (+1C/+1R/−2Q); vs censo BZ1 (0C+16R+12Q): +1C/+2R/−3Q. El COMPLETE es `pabloalboreda voicebox-x-cpu`. Cero cómputo en locales de Rubén, solo lectura Kaggle, kmap intacto solo lectura (nunca cancelar), cero push/cancel/descarga Kaggle, credenciales solo por ruta `~/.kaggle/testing-accounts.json` (valores nunca impresos), nada parado, vigilante sin duplicar.

- Método: `bz1-censo.py` adaptado a `ca1-censo.py` (diff revisado: solo CA1/ca1, salida `ca1-censo.json`, diff repuntado a `bz1-censo.json`/`diff_vs_bz1`/`DIFF_VS_BZ1`; no apunta a sí mismo). `py_compile` OK con `~/.venv-kaggle/bin/python`, concurrencia 10, targets 70 = W28+X28+kmap7+cuota7 (7 cuentas: desintel, descargaintelectual, felipeoctavi0, eduardolicatero, miguelmartinez119, pabloalboreda, descargaintelectual7).
- Corrida única en background: START **06:21:10 MST**, ronda 1 targets=70, ronda 2 retry 7 (kmap ERROR), `CENSO_CA1_DONE 411.9 s`, END **06:28:06 MST rc=0**. Lecturas repartidas 06:21–06:28 MST, no foto instantánea. Evidencia: `ca1-censo.log` + `ca1-censo.json` (`diff_vs_bz1` 4 cambios).
- Resumen: **W 21 COMPLETE + 7 QUEUED** (w-gpu QUEUED 7/7) · **X 1 COMPLETE + 18 RUNNING + 9 QUEUED** (x-gpu QUEUED 7/7) · W+X 22C+18R+16Q · **kmap 7 ERROR** solo lectura · cuota OK 7/7.
- 🔥 Cuota quemada GPU/TPU: **0s/0s en 7/7** (GPU 0s/21600s reserved 0s; TPU 0s/72000s reserved 0s), refresh **2026-12-19T00:00:00.000Z** en 7/7. GPU sigue sin ceder: w-gpu y x-gpu QUEUED 14/14 con cuota intacta.
- Vigilante pid2548 único vivo al inicio (06:20 MST) y al cierre (06:29 MST, etime 11:10); no duplicado, nada parado. 🟡 Repush pid2547 citado en `ESTADO-CA.md` no visible en `ps` ni al inicio ni al cierre; CA1 no lo relanzó (fuera del alcance censo; corresponde a coordinador/CA2 verificar oleadas).

## Tabla por cuenta (W: cpu/cpu2/gpu/tpu · X: cpu/cpu2/gpu/tpu)

| Cuenta | W | X | kmap | Cuota GPU usada/reservada | Cuota TPU usada/reservada | Refresh |
|---|---|---|---|---|---|---|
| desintel | C/C/Q/C | R/R/Q/R | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| descargaintelectual | C/C/Q/C | Q/R/Q/R | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| felipeoctavi0 | C/C/Q/C | Q/R/Q/R | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| eduardolicatero | C/C/Q/C | R/R/Q/R | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| miguelmartinez119 | C/C/Q/C | R/R/Q/R | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| pabloalboreda | C/C/Q/C | C/R/Q/R | ERROR | 0s/0s | 0s/0s | 2026-12-19 |
| descargaintelectual7 | C/C/Q/C | R/R/Q/R | ERROR | 0s/0s | 0s/0s | 2026-12-19 |

C=COMPLETE, R=RUNNING, Q=QUEUED.

## Diff vs BZ

| Serie | BZ1 censo | Cierre BZ / baseline CA | CA1 | Cambio vs cierre BZ |
|---|---|---|---|---|
| W (28) | 21C+7Q | 21C+7Q | 21C+7Q | sin cambio |
| X (28) | 0C+16R+12Q | 0C+17R+11Q | 1C+18R+9Q | +1C/+1R/−2Q, primer COMPLETE X |
| kmap (7) | 7 ERROR | 7 ERROR | 7 ERROR | sin cambio, solo lectura, intacto |
| Cuota GPU/TPU quemada (7) | 0s/0s, refresh 2026-12-19 | 0s/0s, refresh 2026-12-19 | 0s/0s, refresh 2026-12-19 | sin cambio |

Cambios individuales vs `bz1-censo.json` (4): `desintel voicebox-x-cpu2` QUEUED→RUNNING, `miguelmartinez119 voicebox-x-cpu` QUEUED→RUNNING, `pabloalboreda voicebox-x-cpu` RUNNING→COMPLETE, `descargaintelectual7 voicebox-x-tpu` QUEUED→RUNNING. Ningún retroceso. (El +1R que BZ2 ya había visto al cierre BZ está dentro de estos 4; el censo no distingue cuál.)

Relevo: CA2 a descargar el COMPLETE `pabloalboreda voicebox-x-cpu` sin marker anti-duplicado; próximos COMPLETE entre los 18 X RUNNING; GPU (14 QUEUED) sigue sin arrancar pese a cuota 0s quemada; verificar repush pid2547.
