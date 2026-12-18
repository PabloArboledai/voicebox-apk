# Coordinador EX VOICEBOX SOLO KAGGLE — cierre 19:28 MST Dec 17

**Sin audios nuevos netos: 894 wav. X 20 RUNNING + 1 COMPLETE + 7 QUEUED (x-gpu). Loops muertos por reinicio de runtime, relanzados únicos.**

- Relevo EW (894 wav, X21R+7Q, docs 8afb0bf): recibo verificado EX, `git ls-remote origin main` = `8afb0bfc2a5a6c3fce11ccc78489c6800e2618a4` == HEAD local, rc=0 (`ex-lsremote.txt`, 19:09 MST), sin duplicar.
- Loops: vigilante pid20283 / repush pid20424 muertos al verificar 19:09 MST (sin procesos; últimas líneas eu-vigilante 18:50 MST con proxy egress rechazado, eu-repush 18:31 MST PUSH_DONE 28 REPUSH 5; reinicio de runtime ~18:50 MST, no parados por EX). EX los relanzó setsid únicos: vigilante pid47649 (`ex-vigilante.log`, CICLO 0 19:11 MST) y repush pid56700 (`ex-repush.log`, REPUSH 1 19:16 MST fence311 PUSH_DONE 28). Vivos únicos al cierre (elapsed ~16/11 min), sin duplicar.
- Vigilante CICLO 0: DL rc=0 de 3 COMPLETE (miguelmartinez119 x-cpu 252 s y desintel x-cpu 247 s a las 19:16 MST, desintel x-cpu2 114 s a las 19:18 MST); mismos 18 wav por destino, conteo neto sin cambio, markers 34→35. REPUSH 1 relanzó miguelmartinez119 x-cpu v10 y desintel x-cpu v12 (POST ok), SKIP complete-sin-descargar desintel x-cpu2 (vigilante primero, DL ya hecho después; próximo repush lo relanza al tener marker), resto queued/running.
- Censo EX1 propio rc=0, 75/75 targets (W28+X28+Y4+kmap7+cuota8), quota_ok 8/8, 131.6 s, SDK solo lectura (`ex1-censo.py/.json/.log`): W 21 COMPLETE + 7 QUEUED (w-gpu); X 20 RUNNING + 1 COMPLETE (desintel x-cpu2) + 7 QUEUED (x-gpu); Y fernandocarrerar cpu/cpu2/tpu COMPLETE, gpu QUEUED; kmap 7 ERROR solo lectura intacto, nunca tocado/cancelado. Diff vs EW1: 1 cambio (desintel x-cpu2 RUNNING→COMPLETE), cuota sin cambio, wav_diff 0.
- Descarga X COMPLETE: barrido EX2 completo rc=0, 32 candidatos (Y4+X28), cero descargas nuevas/duplicados (`ex2-download.py/.log/.json`): 24 SKIP (4 marker Y/desintel x-cpu2 + 20 con 18 wav ya en destino), 8 QUEUED (x-gpu×7 + y-gpu, status SDK 11–15 s c/u). Wav 894 en `audios/continuo-kaggle`, bytes 975,584,980, RIFF 894/894, markers 35, .part 0. Espera-descarga 1: desintel x-cpu2 (DL rc=0 y marker presente; repush lo relanza en su próximo ciclo).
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
- Docs: ESTADO-EX.md + ex1/ex2 scripts/logs/json en este commit, push con recibo ls-remote (hash en el reporte del coordinador).

Relevo EY: próximos COMPLETE entre los 20 X RUNNING / 7 X QUEUED (gpu); espera-descarga 1 (desintel x-cpu2, marker listo, repush relanza), loops vigilante pid47649 / repush pid56700 sin duplicar (si muertos, relanzar setsid únicos). Y solo queda gpu QUEUED.
