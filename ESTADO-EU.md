# Coordinador EU VOICEBOX SOLO KAGGLE — cierre 17:20 MST Dec 17

**Sin audios nuevos: 894 wav. X pasó a 14 RUNNING + 7 QUEUED (x-gpu) + 7 COMPLETE. Loops relanzados únicos tras muerte por reinicio.**

- Relevo ET (894 wav, X19R+7Q+2C): recibo verificado EU, `git ls-remote origin main` = `8c53023a0ba1b0dc5fe8f31bd6eae2c4817037ba` == HEAD local (primer intento timeout 90 s por egress lento; segundo rc=0, `eu-lsremote.txt`), sin duplicar.
- Loops: vigilante pid4572 / repush pid7700 vivos al relevo 16:33 MST (elapsed 1h35m/1h30m), pero muertos al verificar 16:54–16:56 MST (últimas líneas vigilante 16:50 MST DL pabloalboreda x-tpu rc=1 Connection aborted, repush 16:38 MST PUSH_DONE 28 REPUSH 5; reinicio de runtime, no parados por EU). EU los relanzó setsid únicos 17:00 MST: vigilante pid20283 (`eu-vigilante.log`, CICLO 0 17:00 MST) y repush pid20424 (`eu-repush.log`, REPUSH 1 17:00 MST fence306 PUSH_DONE 28: 24 SKIP queued/running, 3 SKIP complete-sin-descargar x-tpu desintel/descargaintelectual7/pabloalboreda, 1 PUSH pabloalboreda x-cpu v11). Sin duplicar. Intermedio pre-muerte: REPUSH 5 (16:37 MST) relanzó descargaintelectual x-cpu v11 y felipeoctavi0 x-tpu v11 tras descarga vigilante 16:24–16:25 MST; pabloalboreda x-cpu/x-tpu completaron (espera-descarga).
- Censo EU1 propio rc=0, 75/75 targets (W28+X28+Y4+kmap7+cuota8), quota_ok 8/8, 339.3 s, SDK solo lectura (`eu1-censo.py/.json/.log`): W 21 COMPLETE + 7 QUEUED (w-gpu); X 14 RUNNING + 7 QUEUED (x-gpu) + 7 COMPLETE (desintel x-tpu, descargaintelectual x-cpu2/x-tpu, eduardolicatero x-cpu/x-cpu2, pabloalboreda x-tpu, descargaintelectual7 x-tpu); Y fernandocarrerar cpu/cpu2/tpu COMPLETE, gpu QUEUED; kmap 7 ERROR solo lectura intacto, nunca tocado/cancelado. Diff vs ET1: 9 cambios (7 RUNNING→COMPLETE nuevos + descargaintelectual x-cpu y felipeoctavi0 x-tpu COMPLETE→RUNNING por relanzamiento REPUSH 5), cuota sin cambio, wav_diff 0.
- Descarga X COMPLETE: barrido EU2 completo rc=0, 32 candidatos (Y4+X28), cero descargas/duplicados (`eu2-download.py`, `eu2-download.log/.json`); los 7 X COMPLETE tienen 18 wav previos en destino (guarda anti-duplicado SKIP), x-gpu/y-gpu QUEUED verificado por status propio en EU2. Wav 894 en `audios/continuo-kaggle`, bytes 975,584,980, RIFF 894/894, markers 34, .part 0 — idéntico a ET. Espera-descarga 3 (x-tpu desintel/descargaintelectual7/pabloalboreda): el vigilante nuevo intentó su DL en CICLO 0 y timeouteó 900 s c/u por egress lento (17:18–17:19 MST, rc=-1), reintenta en ciclos siguientes; repush los salta complete-sin-descargar hasta que descarguen.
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
- Docs push con recibo: commit EU (ESTADO-EU.md + eu1/eu2 scripts/logs/json) + push; recibo ls-remote == HEAD verificado al cierre o relevo EV verifica sin duplicar.

Relevo EV: próximos COMPLETE entre los 14 X RUNNING / 7 X QUEUED (gpu); espera-descarga 3 x-tpu pendiente de DL vigilante (timeout 900 s, reintenta solo), repush relanzará los COMPLETE descargados, loops vigilante pid20283 / repush pid20424 sin duplicar (si muertos, relanzar setsid únicos). Y solo queda gpu QUEUED.
