# Coordinador FC VOICEBOX SOLO KAGGLE — cierre 21:23 MST Dec 17

**Sin audios nuevos netos: 894 wav. X 20 RUNNING + 1 COMPLETE + 7 QUEUED (x-gpu). Loops muertos por reinicio de runtime, relanzados únicos.**

- Relevo FB (894 wav, X21R+7Q, docs 984ce3f): recibo verificado FC, `git ls-remote https://github.com/PabloArboledai/voicebox-apk.git refs/heads/main` = `984ce3f177b2bf983223ed2394c5015426007256` == HEAD local, rc=0 (`fc-lsremote.txt`, 21:17 MST), sin duplicar.
- Loops: vigilante pid47649 / repush pid56700 muertos al verificar 21:03 MST (sin procesos; últimas líneas ex-vigilante 20:45 MST CICLO 7, ex-repush 20:39 MST PUSH_DONE 28 REPUSH 5; reinicio de runtime ~20:53 MST, uptime VM ~10 min, no parados por FC). FC los relanzó setsid únicos con scripts propios: vigilante pid44670 (`fc-vigilante.py`, `fc-vigilante.log`, CICLO 0 21:17 MST) y repush pid45187 (`fc-repush-loop.sh` + `fc-repush-once.py`, `fc-repush.log`, REPUSH 1 21:17 MST fence316 PUSH_DONE 28). Vivos únicos al cierre, sin duplicar.
- REPUSH 1: SKIP complete-sin-descargar eduardolicatero voicebox-x-tpu (COMPLETE, vigilante primero, .espera-descarga creada), resto queued/running, ningún push nuevo. Vigilante CICLO 0 en curso al cierre (descargará ese COMPLETE y restaurará marker; próximo repush lo relanza).
- Censo FC1 propio rc=0, 75/75 targets (W28+X28+Y4+kmap7+cuota8), quota_ok 8/8, 168.6 s, SDK solo lectura (`fc1-censo.py/.json/.log`): W 21 COMPLETE + 7 QUEUED (w-gpu); X 20 RUNNING + 1 COMPLETE (eduardolicatero voicebox-x-tpu) + 7 QUEUED (x-gpu); Y fernandocarrerar cpu/cpu2/tpu COMPLETE, gpu QUEUED; kmap 7 ERROR solo lectura intacto, nunca tocado/cancelado. Diff vs FB1: 1 cambio (eduardolicatero voicebox-x-tpu RUNNING→COMPLETE), cuota sin cambio, wav_diff 0, espera-descarga 1.
- Descarga X COMPLETE: barrido FC2 completo rc=0, 32 candidatos (Y4+X28), cero descargas nuevas/duplicados (`fc2-download.py/.log/.json`): 24 SKIP (3 marker Y + 21 con 18 wav ya en destino, incluido el COMPLETE eduardolicatero x-tpu), 8 QUEUED (x-gpu×7 + y-gpu, status SDK 19.5–24.7 s c/u). Wav 894 en `audios/continuo-kaggle`, bytes 975,584,980, RIFF/WAVE 894/894, markers 34, .part 0, espera-descarga 1 (eduardolicatero x-tpu, vigilante en curso). Nota: bytes bajaron transitoriamente a 975,178,856 durante la DL del vigilante y volvieron a 975,584,980, mismos nombres, conteo neto sin cambio.
- Oleadas: W cerrada salvo gpu en cola (21C+7Q); X en curso (20R+1C+7Q gpu, repush relanza cada COMPLETE tras descarga del vigilante); Y solo gpu QUEUED (3C+1Q). Sin push directo a Kaggle fuera del repush existente bajo lock (orch kaggle-testing fence316).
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
- Docs: ESTADO-FC.md + fc1/fc2 scripts/logs/json + fc-vigilante.py + fc-repush-once.py + fc-repush-loop.sh + fc-lsremote.txt en este commit, push con recibo ls-remote (hash en el reporte del coordinador).

Relevo FD: próximos COMPLETE entre los 20 X RUNNING / 7 X QUEUED (gpu); espera-descarga 1 (eduardolicatero x-tpu, vigilante CICLO 0 en curso, repush relanza tras marker), loops vigilante pid44670 / repush pid45187 sin duplicar (si muertos, relanzar setsid únicos). Y solo queda gpu QUEUED.
