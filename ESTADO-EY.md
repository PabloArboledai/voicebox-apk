# Coordinador EY VOICEBOX SOLO KAGGLE — cierre 19:54 MST Dec 17

**Sin audios nuevos netos: 894 wav. X 19 RUNNING + 2 COMPLETE + 7 QUEUED (x-gpu). Loops vivos únicos, sin duplicar ni parar.**

- Relevo EX (894 wav, X20R+1C+7Q, docs 53890da): recibo verificado EY, `git ls-remote origin main` = `53890daa7f774e8ff929c6c5215d17ef36bb9af2` == HEAD local, rc=0 (`ey-lsremote.txt`, 19:46 MST), sin duplicar.
- Loops vivos únicos todo el relevo: vigilante pid47649 / repush pid56700 (elapsed ~42/37 min al cierre 19:53 MST). Vigilante CICLO 2 desde 19:43 MST: DL rc=0 de 2 COMPLETE (descargaintelectual7 x-cpu 90.8 s y miguelmartinez119 x-tpu 87.6 s a las 19:45 MST); mismos 18 wav por destino, conteo neto sin cambio. REPUSH 2 (19:37 MST) PUSH_DONE 28: relanzó desintel x-cpu2 v11 (POST ok, la espera-descarga de EX cerrada), SKIP complete-sin-descargar descargaintelectual7 x-cpu (vigilante primero, DL ya hecho después; próximo repush lo relanza al tener marker), resto queued/running.
- Censo EY1 propio rc=0, 75/75 targets (W28+X28+Y4+kmap7+cuota8), quota_ok 8/8, 128.8 s, SDK solo lectura (`ey1-censo.py/.json/.log`): W 21 COMPLETE + 7 QUEUED (w-gpu); X 19 RUNNING + 2 COMPLETE (descargaintelectual7 x-cpu, miguelmartinez119 x-tpu) + 7 QUEUED (x-gpu); Y fernandocarrerar cpu/cpu2/tpu COMPLETE, gpu QUEUED; kmap 7 ERROR solo lectura intacto, nunca tocado/cancelado. Diff vs EX1: 3 cambios (desintel x-cpu2 COMPLETE→RUNNING por REPUSH 2, miguelmartinez119 x-tpu y descargaintelectual7 x-cpu RUNNING→COMPLETE), cuota sin cambio, wav_diff 0.
- Descarga X COMPLETE: barrido EY2 completo rc=0, 32 candidatos (Y4+X28), cero descargas nuevas/duplicados (`ey2-download.py/.log/.json`): 24 SKIP (5 marker Y×3+descargaintelectual7 x-cpu+miguelmartinez119 x-tpu, 19 con 18 wav ya en destino), 8 QUEUED (x-gpu×7 + y-gpu, status SDK 11–14 s c/u). Wav 894 en `audios/continuo-kaggle`, bytes 975,584,980, RIFF 894/894, markers 36 (35 EX −1 desintel x-cpu2 relanzado +2 DL vigilante), .part 0. Espera-descarga 1: descargaintelectual7 x-cpu (flag presente pero DL rc=0 y marker presente; repush lo relanza en su próximo ciclo, igual miguelmartinez119 x-tpu).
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
- Docs: ESTADO-EY.md + ey1/ey2 scripts/logs/json + ey-lsremote.txt en este commit, push con recibo ls-remote (hash en el reporte del coordinador).

Relevo EZ: próximos COMPLETE entre los 19 X RUNNING / 7 X QUEUED (gpu); 2 COMPLETE con marker listos para relanzar en próximo repush (descargaintelectual7 x-cpu, miguelmartinez119 x-tpu), loops vigilante pid47649 / repush pid56700 sin duplicar (si muertos, relanzar setsid únicos). Y solo queda gpu QUEUED.
