# Coordinador EZ VOICEBOX SOLO KAGGLE — cierre 20:11 MST Dec 17

**Sin audios nuevos netos: 894 wav. X 21 RUNNING + 0 COMPLETE + 7 QUEUED (x-gpu). Loops vivos únicos, sin duplicar ni parar.**

- Relevo EY (894 wav, X19R+2C+7Q, docs 3f84f5c): recibo verificado EZ, `git ls-remote origin main` = `3f84f5cb3c858545248ceb67853221b85ec0fc8b` == HEAD local, rc=0 (`ez-lsremote.txt`, 20:05 MST), sin duplicar.
- Loops vivos únicos todo el relevo: vigilante pid47649 / repush pid56700 (elapsed ~59/54 min a las 20:10 MST). REPUSH 3 (19:58 MST) PUSH_DONE 28: relanzó los 2 COMPLETE con marker de EY (descargaintelectual7 x-cpu v11 y miguelmartinez119 x-tpu v11, POST ok), resto queued/running; con eso X quedó 21R+7Q y markers 36→34. Vigilante sigue ciclando (últimas líneas 20:09 MST), sin descargas nuevas netas.
- Censo EZ1 propio rc=0, 75/75 targets (W28+X28+Y4+kmap7+cuota8), quota_ok 8/8, 150.5 s, SDK solo lectura (`ez1-censo.py/.json/.log`): W 21 COMPLETE + 7 QUEUED (w-gpu); X 21 RUNNING + 7 QUEUED (x-gpu), 0 COMPLETE; Y fernandocarrerar cpu/cpu2/tpu COMPLETE, gpu QUEUED; kmap 7 ERROR solo lectura intacto, nunca tocado/cancelado. Diff vs EY1: 2 cambios (miguelmartinez119 x-tpu y descargaintelectual7 x-cpu COMPLETE→RUNNING por REPUSH 3), cuota sin cambio, wav_diff 0, espera-descarga 0.
- Descarga X COMPLETE: barrido EZ2 completo rc=0, 32 candidatos (Y4+X28), cero descargas nuevas/duplicados (`ez2-download.py/.log/.json`): 24 SKIP (3 marker Y + 21 con 18 wav ya en destino), 8 QUEUED (x-gpu×7 + y-gpu, status SDK 12.0–14.4 s c/u). Wav 894 en `audios/continuo-kaggle`, bytes 975,584,980, RIFF 894/894, markers 34, .part 0, espera-descarga 0.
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

- Nota cuota: definición SDK (GPU total 21600s=6h); usada=0 y reserved=0 en 8/8. w/x/y-gpu QUEUED, Kaggle sigue sin ceder GPU.
- Docs: ESTADO-EZ.md + ez1/ez2 scripts/logs/json + ez-lsremote.txt en este commit, push con recibo ls-remote (hash en el reporte del coordinador).

Relevo FA: próximos COMPLETE entre los 21 X RUNNING / 7 X QUEUED (gpu); loops vigilante pid47649 / repush pid56700 sin duplicar (si muertos, relanzar setsid únicos). Y solo queda gpu QUEUED.
