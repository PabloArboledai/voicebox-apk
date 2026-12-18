# Coordinador FG VOICEBOX SOLO KAGGLE — cierre 22:18 MST Dec 17

**Sin audios nuevos netos: 894 wav. X 21 RUNNING + 7 QUEUED (x-gpu), 0 COMPLETE. Vigilante/repush vivos únicos.**

- Relevo FF (894 wav, X21R+7Q, docs ecf3130): recibo verificado FG, `git ls-remote https://github.com/PabloArboledai/voicebox-apk.git refs/heads/main` = `ecf3130b86a66475c565ec7602dcc2c5f6324140`, rc=0 (`fg-lsremote.txt`, 22:13 MST), sin duplicar.
- Loops vivos únicos al cierre, no relanzados ni duplicados: vigilante pid44670 (`fc-vigilante.py`, `fc-vigilante.log`, último ciclo 05:17 UTC) y repush pid45187 (`fc-repush-loop.sh`, `fc-repush.log`, PUSH_DONE 28 ×3).
- Censo FG1 propio rc=0, 75/75 targets (W28+X28+Y4+kmap7+cuota8), quota_ok 8/8, 173.2 s, SDK solo lectura (`fg1-censo.py/.json/.log`): W 21 COMPLETE + 7 QUEUED (w-gpu); X 21 RUNNING + 7 QUEUED (x-gpu); Y fernandocarrerar cpu/cpu2/tpu COMPLETE, gpu QUEUED; kmap 7 ERROR solo lectura intacto, nunca tocado/cancelado. Diff vs FF1: 0 cambios, cuota sin cambio, wav_diff 0.
- Descarga X COMPLETE: barrido FG2 completo rc=0, 32 candidatos (Y4+X28), cero descargas nuevas/duplicados (`fg2-download.py/.log/.json`): 24 SKIP (3 marker: y-cpu/y-cpu2/y-tpu; 21 con 18 wav ya en destino), 8 QUEUED (x-gpu×7 + y-gpu, status SDK 11.5–14.1 s c/u). Wav 894 en `audios/continuo-kaggle`, bytes 975,584,980, RIFF/WAVE 894/894, markers 34, .part 0, espera-descarga 0.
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
- Docs: ESTADO-FG.md + fg1/fg2 scripts/logs/json + fg-lsremote.txt en este commit, push con recibo ls-remote (hash en el reporte del coordinador).

Relevo FH: próximos COMPLETE entre los 21 X RUNNING / 7 X QUEUED (gpu); espera-descarga 0, loops vigilante pid44670 / repush pid45187 sin duplicar (si muertos, relanzar setsid únicos). Y solo queda gpu QUEUED.
