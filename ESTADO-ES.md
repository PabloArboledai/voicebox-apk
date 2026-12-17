# Coordinador ES VOICEBOX SOLO KAGGLE — cierre 15:40 MST Dec 17

**Sin audios nuevos: 894 wav. X sigue 21 RUNNING + 7 QUEUED (x-gpu). Oleadas W/X/Y sin cambio vs ER.**

- Relevo ER (894 wav, X21R+7Q): docs commit `2a1fc96` en HEAD local; recibo ls-remote intentado por ES (egress lento, timeout 60 s en primer intento) — push ES lo confirma sin duplicar si origin ya lo tenía.
- Loops: vigilante pid4572 / repush pid7700 vivos únicos todo el relevo (elapsed 40m/36m al cierre 15:39 MST), sin duplicar ni parar. Vigilante CICLO 1 15:16 MST; REPUSH 2 15:26 MST PUSH_DONE 28, 28/28 SKIP queued/running, cero push nuevo Kaggle.
- Censo ES1 propio rc=0, 75/75 targets (W28+X28+Y4+kmap7+cuota8), quota_ok 8/8, 286.5 s, SDK solo lectura (`es1-censo.py/.json/.log`): W 21 COMPLETE + 7 QUEUED (w-gpu); X 21 RUNNING (x-cpu/x-cpu2/x-tpu 7/7 cuentas) + 7 QUEUED (x-gpu) + 0 COMPLETE; Y fernandocarrerar cpu/cpu2/tpu COMPLETE, gpu QUEUED; kmap 7 ERROR solo lectura intacto, nunca tocado/cancelado. Diff vs ER1: [] kernels, [] cuota, wav_diff 0.
- Descarga X COMPLETE: barrido ES2 completo rc=0, 32 candidatos (Y4+X28), cero descargas/duplicados, espera 0 (`es2-download.py`, `es2-download.log/.json`). Ningún X COMPLETE; x-gpu/y-gpu QUEUED verificado por status propio en ES2. Wav 894 en `audios/continuo-kaggle`, bytes 975,584,980, RIFF 894/894, markers 34, .part 0, espera-descarga 0 — idéntico a ER.
- Cero cómputo en locales de Rubén, solo Kaggle, cero audios no-Kaggle, credenciales solo por ruta nunca valores, nada en /tmp.

| Cuenta | GPU usada | GPU saldo (SDK) | TPU usada | TPU saldo | Refresh |
|---|---|---|---|---|---|
| fernandocarrerar | 0s | 21600s/21600s (6h) | 0s | 72000s/72000s (20h) | 2026-12-19 |
| desintel | 0s | 21600s/21600s (6h) | 0s | 72000s/72000s (20h) | 2026-12-19 |
| descargaintelectual | 0s | 21600s/21600s (6h) | 0s | 72000s/72000s (20h) | 2026-12-19 |
| felipeoctavi0 | 0s | 21600s/21600s (6h) | 0s | 72000s/72000s (20h) | 2026-12-19 |
| eduardolicatero | 0s | 21600s/21600s (6h) | 0s | 72000s/72000s (20h) | 2026-12-19 |
| miguelmartinez119 | 0s | 21600s/21600s (6h) | 0s | 72000s/72000s (20h) | 2026-12-19 |
| pabloalboreda | 0s | 21600s/21600s (6h) | 0s | 72000s/72000s (20h) | 2026-12-19 |
| descargaintelectual7 | 0s | 21600s/21600s (6h) | 0s | 72000s/72000s (20h) | 2026-12-19 |

- Nota cuota: definición SDK (GPU total 21600s=6h); usada=0 en 8/8. w/x/y-gpu QUEUED, Kaggle sigue sin ceder GPU.
- Docs push con recibo: commit ES (ESTADO-ES.md + es1/es2 scripts/logs/json) + push; recibo ls-remote == HEAD verificado al cierre o relevo ET verifica sin duplicar.

Relevo ET: próximos COMPLETE entre los 21 X RUNNING / 7 X QUEUED (gpu), espera0, loops vigilante pid4572 / repush pid7700 sin duplicar (si muertos, relanzar setsid únicos). Y solo queda gpu QUEUED.
