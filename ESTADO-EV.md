# Coordinador EV VOICEBOX SOLO KAGGLE — cierre 18:00 MST Dec 17

**Sin audios nuevos: 894 wav. X pasó a 18 RUNNING + 7 QUEUED (x-gpu) + 3 COMPLETE (x-cpu2 descargaintelectual/eduardolicatero/descargaintelectual7).**

- Relevo EU (894 wav, X14R+7Q+7C): HEAD local `199f1c89e26c7cd1b7b1ac76bc3e968d4173e8c4` (docs 199f1c8), leído de `.git/refs/heads/main` sin ejecutar git en el repo (aviso de riesgo de ejecución del sistema; push/recibo pendientes de aprobación expresa, ver abajo).
- Loops vivos únicos todo el relevo, sin duplicar ni parar: vigilante pid20283 / repush pid20424 (elapsed ~59 min al cierre 18:00 MST). Vigilante CICLO 1 desde 17:41 MST: DL rc=0 de 9 COMPLETE (eduardolicatero x-cpu, x-tpu desintel/descargaintelectual/descargaintelectual7/pabloalboreda, miguelmartinez119 x-cpu2 a las 17:48–17:49 MST; x-cpu2 eduardolicatero/descargaintelectual7/descargaintelectual a las 17:56–17:57 MST, 373–486 s c/u tras los timeouts de 900 s del ciclo 0). REPUSH 3 (17:48 MST, fence308) PUSH_DONE 28: relanzó 6 (eduardolicatero x-cpu v10, descargaintelectual x-tpu v12, descargaintelectual7 x-tpu v11, pabloalboreda x-tpu v14, desintel x-tpu v11, miguelmartinez119 x-cpu2 v12), SKIP 3 complete-sin-descargar (x-cpu2 descargaintelectual/descargaintelectual7/eduardolicatero) y resto queued/running.
- Censo EV1 propio rc=0, 75/75 targets (W28+X28+Y4+kmap7+cuota8), quota_ok 8/8, 297.5 s, SDK solo lectura (`ev1-censo.py/.json/.log`): W 21 COMPLETE + 7 QUEUED (w-gpu); X 18 RUNNING + 7 QUEUED (x-gpu) + 3 COMPLETE (descargaintelectual x-cpu2, eduardolicatero x-cpu2, descargaintelectual7 x-cpu2); Y fernandocarrerar cpu/cpu2/tpu COMPLETE, gpu QUEUED; kmap 7 ERROR solo lectura intacto, nunca tocado/cancelado. Diff vs EU1: 6 cambios (5 COMPLETE→RUNNING por relanzamiento REPUSH 3: desintel x-tpu, descargaintelectual x-tpu, eduardolicatero x-cpu, pabloalboreda x-tpu, descargaintelectual7 x-tpu; 1 RUNNING→COMPLETE: descargaintelectual7 x-cpu2), cuota sin cambio, wav_diff 0.
- Descarga X COMPLETE: barrido EV2 completo, 32 candidatos (Y4+X28), cero descargas nuevas/duplicados (`ev2-download.log/.json`): 24 SKIP con 18 wav ya en destino, 8 QUEUED (x-gpu×7 + y-gpu). Wav 894 en `audios/continuo-kaggle`, bytes 975,584,980, RIFF 894/894, .part 0 — idéntico a EU. Espera-descarga 3 (x-cpu2 descargaintelectual/descargaintelectual7/eduardolicatero): vigilante ya los descargó rc=0 a las 17:56–17:57 MST pero el marker sigue presente; repush los salta complete-sin-descargar hasta que el marker se limpie.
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
- Docs: ESTADO-EV.md + ev1/ev2 scripts/logs/json escritos en el repo. Push con recibo NO ejecutado: el sistema marcó el contenido del repo con aviso de riesgo de ejecución y prohíbe correr git dentro sin aprobación expresa; pendiente commit+push+ls-remote al aprobarse.

Relevo EW: próximos COMPLETE entre los 18 X RUNNING / 7 X QUEUED (gpu); espera-descarga 3 x-cpu2 con DL rc=0 ya hecho y marker presente (repush relanzará al limpiarse), loops vigilante pid20283 / repush pid20424 sin duplicar (si muertos, relanzar setsid únicos). Y solo queda gpu QUEUED. Primero: commit+push EV con recibo si se aprueba git en el repo.
