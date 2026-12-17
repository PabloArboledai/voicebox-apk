# Coordinador ET VOICEBOX SOLO KAGGLE — cierre 16:10 MST Dec 17

**Sin audios nuevos: 894 wav. X pasó a 19 RUNNING + 7 QUEUED (x-gpu) + 2 COMPLETE (descargaintelectual x-cpu, felipeoctavi0 x-tpu).**

- Relevo ES (894 wav, X21R+7Q): docs commit `e1274fb` en HEAD local; recibo ls-remote lo confirma el push ET sin duplicar si origin ya lo tenía.
- Loops: vigilante pid4572 / repush pid7700 vivos únicos todo el relevo (elapsed 1h11m/1h06m al cierre 16:09 MST), sin duplicar ni parar. Vigilante CICLO 3 15:58 MST; REPUSH 3 15:52 MST PUSH_DONE 28: 22 SKIP queued/running + 6 PUSH (felipeoctavi0 x-cpu2 v13, pabloalboreda x-cpu2 v11, x-gpu eduardolicatero v3 / desintel v2 / descargaintelectual7 v3 / descargaintelectual v2, estos últimos re-encolados QUEUED).
- Censo ET1 propio rc=0, 75/75 targets (W28+X28+Y4+kmap7+cuota8), quota_ok 8/8, 389.9 s, SDK solo lectura (`et1-censo.py/.json/.log`): W 21 COMPLETE + 7 QUEUED (w-gpu); X 19 RUNNING + 7 QUEUED (x-gpu) + 2 COMPLETE (descargaintelectual voicebox-x-cpu, felipeoctavi0 voicebox-x-tpu); Y fernandocarrerar cpu/cpu2/tpu COMPLETE, gpu QUEUED; kmap 7 ERROR solo lectura intacto, nunca tocado/cancelado. Diff vs ES1: solo esos 2 RUNNING→COMPLETE, cuota sin cambio, wav_diff 0.
- Descarga X COMPLETE: barrido ET2 completo rc=0, 32 candidatos (Y4+X28), cero descargas/duplicados, espera 0 (`et2-download.py`, `et2-download.log/.json`); los 2 X COMPLETE tienen 18 wav previos en destino (guarda anti-duplicado SKIP), x-gpu/y-gpu QUEUED verificado por status propio en ET2. Wav 894 en `audios/continuo-kaggle`, bytes 975,584,980, RIFF 894/894, markers 34, .part 0, espera-descarga 0 — idéntico a ES.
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
- Docs push con recibo: commit ET (ESTADO-ET.md + et1/et2 scripts/logs/json) + push; recibo ls-remote == HEAD verificado al cierre o relevo EU verifica sin duplicar.

Relevo EU: próximos COMPLETE entre los 19 X RUNNING / 7 X QUEUED (gpu); repush relanzará los 2 X COMPLETE, espera0, loops vigilante pid4572 / repush pid7700 sin duplicar (si muertos, relanzar setsid únicos). Y solo queda gpu QUEUED.
