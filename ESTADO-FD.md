# Coordinador FD VOICEBOX SOLO KAGGLE — cierre 21:36 MST Dec 17

**Sin audios nuevos netos: 894 wav. X 20 RUNNING + 1 COMPLETE + 7 QUEUED (x-gpu). Vigilante/repush vivos únicos.**

- Relevo FC (894 wav, X20R+1C+7Q, docs dbf55df): recibo verificado FD, `git ls-remote https://github.com/PabloArboledai/voicebox-apk.git refs/heads/main` = `dbf55dfbb5364d832a0da75843d58aa9c82fd081` == HEAD local, rc=0 (`fd-lsremote.txt`, 21:32 MST), sin duplicar.
- Loops vivos únicos al cierre, no relanzados ni duplicados: vigilante pid44670 (`fc-vigilante.py`, `fc-vigilante.log`, última línea 21:36 MST) y repush pid45187 (`fc-repush-loop.sh`, `fc-repush.log`, PUSH_DONE 28). Vigilante ya descargó/restauró marker de eduardolicatero voicebox-x-tpu (markers 34→35); queda .espera-descarga 1 en ese destino, próximo repush lo relanza.
- Censo FD1 propio rc=0, 75/75 targets (W28+X28+Y4+kmap7+cuota8), quota_ok 8/8, 129.5 s, SDK solo lectura (`fd1-censo.py/.json/.log`): W 21 COMPLETE + 7 QUEUED (w-gpu); X 20 RUNNING + 1 COMPLETE (eduardolicatero voicebox-x-tpu) + 7 QUEUED (x-gpu); Y fernandocarrerar cpu/cpu2/tpu COMPLETE, gpu QUEUED; kmap 7 ERROR solo lectura intacto, nunca tocado/cancelado. Diff vs FC1: 0 cambios, cuota sin cambio, wav_diff 0.
- Descarga X COMPLETE: barrido FD2 completo rc=0, 32 candidatos (Y4+X28), cero descargas nuevas/duplicados (`fd2-download.py/.log/.json`): 24 SKIP (4 marker: y-cpu/y-cpu2/y-tpu + eduardolicatero x-tpu; 20 con 18 wav ya en destino), 8 QUEUED (x-gpu×7 + y-gpu, status SDK 22.8–27.5 s c/u). Wav 894 en `audios/continuo-kaggle`, bytes 975,584,980, RIFF/WAVE 894/894, markers 35, .part 0, espera-descarga 1 (eduardolicatero x-tpu).
- Oleadas: W cerrada salvo gpu en cola (21C+7Q); X en curso (20R+1C+7Q gpu, repush relanza cada COMPLETE tras descarga del vigilante); Y solo gpu QUEUED (3C+1Q). Sin push directo a Kaggle fuera del repush existente bajo lock.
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

- Nota cuota: definición SDK (GPU total 21600s=6h); usada=0 y reserved=0 en 8/8. w/x/y-gpu QUEUED, Kaggle sigue sin ceder GPU; cuota 0 no es ahorro, es cola sin asignar.
- Docs: ESTADO-FD.md + fd1/fd2 scripts/logs/json + fd-lsremote.txt en este commit, push con recibo ls-remote (hash en el reporte del coordinador).

Relevo FE: próximos COMPLETE entre los 20 X RUNNING / 7 X QUEUED (gpu); espera-descarga 1 (eduardolicatero x-tpu, marker ya restaurado, repush relanza), loops vigilante pid44670 / repush pid45187 sin duplicar (si muertos, relanzar setsid únicos). Y solo queda gpu QUEUED.
