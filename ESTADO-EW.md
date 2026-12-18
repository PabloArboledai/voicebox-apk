# Coordinador EW VOICEBOX SOLO KAGGLE — cierre 18:36 MST Dec 17

**Sin audios nuevos: 894 wav. X pasó a 21 RUNNING + 7 QUEUED (x-gpu), 0 COMPLETE en censo EW1.**

- Relevo EV (894 wav, X18R+7Q+3C): ESTADO-EV.md estaba sin commit por aviso de riesgo de ejecución; con la autorización permanente de Rubén se ejecuta git en el repo propio y se incluye en este commit+push con recibo (ver abajo). HEAD previo `199f1c89e26c7cd1b7b1ac76bc3e968d4173e8c4` (docs EU 199f1c8).
- Loops vivos únicos todo el relevo, sin duplicar ni parar: vigilante pid20283 / repush pid20424 (elapsed ~1h35 al cierre 18:36 MST). REPUSH 4 (18:10 MST) PUSH_DONE 28: relanzó los 3 x-cpu2 COMPLETE de EV (descargaintelectual7 v11, eduardolicatero v11, descargaintelectual v12), resto queued/running. REPUSH 5 (18:31 MST) PUSH_DONE 28: miguelmartinez119 x-cpu COMPLETE complete-sin-descargar (vigilante primero), resto queued/running. Vigilante CICLO 3 desde 18:26 MST en curso.
- Censo EW1 propio rc=0, 75/75 targets (W28+X28+Y4+kmap7+cuota8), quota_ok 8/8, 511.5 s, SDK solo lectura (`ew1-censo.py/.json/.log`): W 21 COMPLETE + 7 QUEUED (w-gpu); X 21 RUNNING + 7 QUEUED (x-gpu); Y fernandocarrerar cpu/cpu2/tpu COMPLETE, gpu QUEUED; kmap 7 ERROR solo lectura intacto, nunca tocado/cancelado. Diff vs EV1: 3 cambios (x-cpu2 descargaintelectual/eduardolicatero/descargaintelectual7 COMPLETE→RUNNING por REPUSH 4), cuota sin cambio, wav_diff 0.
- Descarga X COMPLETE: barrido EW2 completo rc=0, 32 candidatos (Y4+X28), cero descargas nuevas/duplicados (`ew2-download.py/.log/.json`): 24 SKIP (3 marker Y + 21 con 18 wav ya en destino), 8 QUEUED (x-gpu×7 + y-gpu, status SDK 126–136 s c/u). Wav 894 en `audios/continuo-kaggle`, bytes 975,584,980, RIFF 894/894, markers 34, .part 0 — idéntico a EV. Espera-descarga 1: miguelmartinez119 x-cpu (COMPLETE según REPUSH 5 18:31 MST, con 18 wav previos en destino; vigilante lo descarga/restaura marker, repush lo salta complete-sin-descarga hasta limpiarse).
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
- Docs: ESTADO-EV.md + ESTADO-EW.md + ev1/ev2/ew1/ew2 scripts/logs/json en este commit, push con recibo ls-remote (hash en el reporte del coordinador).

Relevo EX: próximos COMPLETE entre los 21 X RUNNING / 7 X QUEUED (gpu); espera-descarga 1 (miguelmartinez119 x-cpu, vigilante primero), loops vigilante pid20283 / repush pid20424 sin duplicar (si muertos, relanzar setsid únicos). Y solo queda gpu QUEUED.
