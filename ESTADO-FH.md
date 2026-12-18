# Coordinador FH VOICEBOX SOLO KAGGLE — cierre 22:32 MST Dec 17

**894 wav (sin netos nuevos: la descarga COMPLETE sobrescribió nombres). X 20 RUNNING + 7 QUEUED (x-gpu) + 1 COMPLETE ya descargado. Vigilante/repush vivos únicos.**

- Relevo FG (894 wav, X21R+7Q, docs ac4bb44): recibo verificado FH, `git ls-remote https://github.com/PabloArboledai/voicebox-apk.git refs/heads/main` = `ac4bb44c86f27dfb47ccf7680a8c83cc60b3bc4c`, rc=0 (`fh-lsremote.txt`, 22:24 MST), sin duplicar.
- Loops vivos únicos al cierre, no relanzados ni duplicados: vigilante pid44670 (`fc-vigilante.py`, ciclo 5 05:27 UTC) y repush pid45187 (`fc-repush-loop.sh`, PUSH_DONE 28 ×4, último 05:21 UTC; próximo ciclo relanza el COMPLETE ya descargado).
- Censo FH1 propio rc=0, 75/75 targets (W28+X28+Y4+kmap7+cuota8), quota_ok 8/8, 124.4 s, SDK solo lectura (`fh1-censo.py/.json/.log`): W 21 COMPLETE + 7 QUEUED (w-gpu); X 20 RUNNING + 7 QUEUED (x-gpu) + 1 COMPLETE; Y fernandocarrerar cpu/cpu2/tpu COMPLETE, gpu QUEUED; kmap 7 ERROR solo lectura intacto, nunca tocado/cancelado. Diff vs FG1: 1 cambio, `felipeoctavi0 voicebox-x-cpu2 RUNNING→COMPLETE`, cuota sin cambio, wav_diff 0.
- Descarga X COMPLETE: barrido FH2 completo rc=0, 32 candidatos (Y4+X28), cero descargas nuevas/duplicados por FH2 (`fh2-download.py/.log/.json`): 24 SKIP (3 marker: y-cpu/y-cpu2/y-tpu; 21 con 18 wav ya en destino, incluido felipeoctavi0 x-cpu2), 8 QUEUED (x-gpu×7 + y-gpu, status SDK 18.5–22.7 s c/u). El vigilante (ciclo 5) descargó felipeoctavi0 x-cpu2 COMPLETE 05:29:37 UTC rc=0 (79.4 s) y escribió `.descargado`: markers 34→35, espera-descarga queda 1 (se limpia al relanzar el repush). Wav 894 en `audios/continuo-kaggle`, bytes 975,584,980, RIFF/WAVE 894/894, .part 0.
- Oleadas: W cerrada salvo gpu en cola (21C+7Q); X en curso (20R+7Q gpu+1C descargado, repush relanza cada COMPLETE tras descarga del vigilante); Y solo gpu QUEUED (3C+1Q). Sin push directo a Kaggle fuera del repush existente bajo lock.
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
| descargaintelectual7 | 0s | 21600s/21600s (6h) | 0s | 72000s/21600s (20h) | 2026-12-19 |

- Nota cuota: definición SDK (GPU total 21600s=6h); usada=0 y reserved=0 en 8/8. w/x/y-gpu QUEUED, Kaggle sigue sin ceder GPU; cuota 0 no es ahorro, es cola sin asignar.
- Docs: ESTADO-FH.md + fh1/fh2 scripts/logs/json + fh-lsremote.txt en este commit, push con recibo ls-remote (hash en el reporte del coordinador).

Relevo FI: próximos COMPLETE entre los 20 X RUNNING / 7 X QUEUED (gpu); felipeoctavi0 x-cpu2 COMPLETE ya descargado (marker puesto, espera-descarga 1 hasta que el repush lo relance y la limpie), loops vigilante pid44670 / repush pid45187 sin duplicar (si muertos, relanzar setsid únicos). Y solo queda gpu QUEUED.
