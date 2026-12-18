# Coordinador FI VOICEBOX SOLO KAGGLE — cierre 22:54 MST Dec 17

**894 wav (sin netos nuevos: las descargas COMPLETE sobrescribieron nombres). X 19 RUNNING + 9 QUEUED + 0 COMPLETE al cierre (los 3 COMPLETE del censo ya descargados y relanzados). Vigilante/repush relanzados únicos tras morir, vivos al cierre.**

- Relevo FH (894 wav, X20R+7Q+1C, docs 666d9bd): recibo verificado FI, `git ls-remote https://github.com/PabloArboledai/voicebox-apk.git refs/heads/main` = `666d9bd278711786b74ed0d1132b0029409a7bf6`, rc=0 (`fi-lsremote.txt`, 22:39 MST), sin duplicar.
- Loops: vigilante pid44670 y repush pid45187 vivos a las 05:43 UTC y muertos verificados a las 05:46 UTC (sin procesos, logs parados en ciclo 6 / REPUSH 5); relanzados únicos setsid 05:50 UTC, vivos al cierre: vigilante pid27237 (`fc-vigilante.py`, CICLO 0 05:50:44 UTC) y repush pid27273 (`fc-repush-loop.sh`, REPUSH 1 05:50:46 UTC, PUSH_DONE 28). No duplicados.
- Censo FI1 propio rc=0, 75/75 targets (W28+X28+Y4+kmap7+cuota8), quota_ok 8/8, 181.2 s, SDK solo lectura (`fi1-censo.py/.json/.log`): W 21 COMPLETE + 7 QUEUED (w-gpu); X 18 RUNNING + 7 QUEUED (x-gpu) + 3 COMPLETE; Y fernandocarrerar cpu/cpu2/tpu COMPLETE, gpu QUEUED; kmap 7 ERROR solo lectura intacto, nunca tocado/cancelado. Diff vs FH1: 2 cambios, `pabloalboreda voicebox-x-cpu RUNNING→COMPLETE` y `pabloalboreda voicebox-x-tpu RUNNING→COMPLETE`, cuota sin cambio. Nota: felipeoctavi0 x-cpu2 leyó COMPLETE en el censo por lag; el repush 5 ya lo había relanzado (POST RUNNING) y FI4 lo confirma RUNNING.
- Descarga X COMPLETE: barrido FI2 completo rc=0, 32 candidatos (Y4+X28), cero descargas nuevas por FI2 (`fi2-download.py/.log/.json`): 24 SKIP (4 marker: y-cpu/y-cpu2/y-tpu + pabloalboreda x-cpu; 20 con 18 wav ya en destino), 8 QUEUED (x-gpu×7 + y-gpu, status SDK 13.5–17.4 s c/u). El vigilante (ciclo 6) descargó pabloalboreda x-cpu COMPLETE 05:43:54 UTC rc=0 (230.0 s, sha manifest 12/12) y escribió `.descargado`; su descarga de pabloalboreda x-tpu falló rc=1 05:44:17 UTC (RemoteDisconnected) dejando sha manifest 1/12 en destino, así que FI3 la re-descargó dirigida a staging rc=0 (69.6 s, 27 archivos, 18 wav RIFF 18/18, sha manifest 12/12) y movió con marker (`fi3-download-xtpu.py`, `fi3-download.log/.json`). Wav 894 en `audios/continuo-kaggle`, bytes 975,584,980, RIFF/WAVE 894/894, .part 0, markers 34 y espera-descarga 0 al cierre (el repush FI relanzó pabloalboreda x-cpu v12 y x-tpu v15, POST QUEUED, limpiando marker/espera; FI4 status solo lectura rc=0 confirma felipeoctavi0 x-cpu2 RUNNING, pabloalboreda x-cpu QUEUED, pabloalboreda x-tpu QUEUED).
- Oleadas: W cerrada salvo gpu en cola (21C+7Q); X en curso (19R+9Q: 7 x-gpu + pabloalboreda x-cpu/x-tpu relanzados en cola, 0 COMPLETE pendientes; repush relanza cada COMPLETE tras descarga del vigilante); Y solo gpu QUEUED (3C+1Q). Sin push directo a Kaggle fuera del repush existente bajo lock `kaggle-testing`.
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
- Docs: ESTADO-FI.md + fi1/fi2/fi3/fi4 scripts/logs/json + fi-lsremote.txt en este commit, push con recibo ls-remote (hash en el reporte del coordinador).

Relevo FJ: próximos COMPLETE entre los 19 X RUNNING / 9 X QUEUED; sin COMPLETE pendientes de descarga al cierre (markers 34, espera 0), loops vigilante pid27237 / repush pid27273 sin duplicar (si muertos, relanzar setsid únicos). Ojo: si una descarga del vigilante da rc!=0, verificar sha manifest en destino antes de darla por descargada (caso x-tpu FI, FI2 SKIP por 18 wav previos no lo detectó). Y solo queda gpu QUEUED.
