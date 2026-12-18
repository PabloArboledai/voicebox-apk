# Coordinador FE VOICEBOX SOLO KAGGLE — cierre 21:55 MST Dec 17

**Sin audios nuevos netos: 894 wav. X 21 RUNNING + 7 QUEUED (x-gpu), 0 COMPLETE. Vigilante/repush vivos únicos.**

- Relevo FD (894 wav, X20R+1C+7Q, docs e53fc02): recibo verificado FE, `git ls-remote https://github.com/PabloArboledai/voicebox-apk.git refs/heads/main` = `e53fc02fadede72bbd22d36587f6df78bdc8b7e4`, rc=0 (`fe-lsremote.txt`, 21:52 MST), sin duplicar.
- Loops vivos únicos al cierre, no relanzados ni duplicados: vigilante pid44670 (`fc-vigilante.py`, `fc-vigilante.log`) y repush pid45187 (`fc-repush-loop.sh`, `fc-repush.log`, PUSH_DONE 28 ×2). El repush ya relanzó eduardolicatero voicebox-x-tpu (PUSH v10, POST RUNNING): por eso X pasó 20R+1C → 21R+0C, markers 35→34 y espera-descarga 1→0.
- Censo FE1 propio rc=0, 75/75 targets (W28+X28+Y4+kmap7+cuota8), quota_ok 8/8, 128.1 s, SDK solo lectura (`fe1-censo.py/.json/.log`): W 21 COMPLETE + 7 QUEUED (w-gpu); X 21 RUNNING + 7 QUEUED (x-gpu); Y fernandocarrerar cpu/cpu2/tpu COMPLETE, gpu QUEUED; kmap 7 ERROR solo lectura intacto, nunca tocado/cancelado. Diff vs FD1: 1 cambio (eduardolicatero voicebox-x-tpu COMPLETE→RUNNING, relanzado por repush), cuota sin cambio, wav_diff 0.
- Descarga X COMPLETE: barrido FE2 completo rc=0, 32 candidatos (Y4+X28), cero descargas nuevas/duplicados (`fe2-download.py/.log/.json`): 24 SKIP (3 marker: y-cpu/y-cpu2/y-tpu; 21 con 18 wav ya en destino, incluido eduardolicatero x-tpu), 8 QUEUED (x-gpu×7 + y-gpu, status SDK 11.7–14.3 s c/u). Wav 894 en `audios/continuo-kaggle`, bytes 975,584,980, RIFF/WAVE 894/894, markers 34, .part 0, espera-descarga 0.
- Oleadas: W cerrada salvo gpu en cola (21C+7Q); X en curso (21R+7Q gpu, repush relanza cada COMPLETE tras descarga del vigilante); Y solo gpu QUEUED (3C+1Q). Sin push directo a Kaggle fuera del repush existente bajo lock.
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
- Docs: ESTADO-FE.md + fe1/fe2 scripts/logs/json + fe-lsremote.txt en este commit, push con recibo ls-remote (hash en el reporte del coordinador).

Relevo FF: próximos COMPLETE entre los 21 X RUNNING / 7 X QUEUED (gpu); espera-descarga 0, loops vigilante pid44670 / repush pid45187 sin duplicar (si muertos, relanzar setsid únicos). Y solo queda gpu QUEUED.
