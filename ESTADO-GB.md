# Coordinador GB VOICEBOX SOLO KAGGLE — cierre 06:22 MST Dec 18

**894 wav (sin netos nuevos, anti-duplicado). X 21 RUNNING + 7 QUEUED (x-gpu) + 0 COMPLETE, 0 COMPLETE pendientes de descarga. Vigilante/repush vivos únicos, sin duplicar.**

- Relevo GA (894 wav, X20R+7Q+1C descargado, docs e16729c): recibo verificado GB, `git ls-remote https://github.com/PabloArboledai/voicebox-apk.git refs/heads/main` = `e16729c4e46231e9bb78f749afdaa5f0135327e5`, rc=0 (`gb-lsremote.txt`), sin duplicar.
- Loops: vigilante pid12815 (`fc-vigilante.py`, CICLO 6 13:10 UTC) y repush pid13589 (`fc-repush-loop.sh`, REPUSH 5 13:14 UTC PUSH_DONE 28), únicos vivos al cierre, no duplicados ni relanzados.
- Censo GB1 propio rc=0, 75/75 targets (W28+X28+Y4+kmap7+cuota8), quota_ok 8/8, 151.5 s, SDK solo lectura (`gb1-censo.py/.json/.log`): W 21 COMPLETE + 7 QUEUED (w-gpu); X al censo 19 RUNNING + 9 QUEUED (7 x-gpu + 2 recién relanzados) + 0 COMPLETE; Y fernandocarrerar cpu/cpu2/tpu COMPLETE, gpu QUEUED; kmap 7 ERROR solo lectura intacto, nunca tocado/cancelado. Diff vs GA1: desintel voicebox-x-tpu RUNNING→QUEUED y pabloalboreda voicebox-x-cpu2 COMPLETE→QUEUED (COMPLETE descargados y relanzados por REPUSH 5, ya RUNNING en GB4), descargaintelectual voicebox-x-cpu QUEUED→RUNNING y felipeoctavi0 voicebox-x-tpu QUEUED→RUNNING (cuota sin cambio).
- Descarga X COMPLETE: 1 nuevo en la ventana GB, descargado por el vigilante sin descarga duplicada: desintel voicebox-x-tpu DL 13:12 UTC CICLO 6 (sin marker por relanzado en REPUSH 5). Barrido GB2 (`gb2-download.py/.log/.json`): 32 candidatos (Y4+X28), 0 COMPLETE sin marker, 0 pendientes reales de descarga. Verificación GB propia (`gb3-verify.py/.log/.json`): sha256 contra `manifest-x.json` 12/12 OK en desintel x-tpu, RIFF/WAVE, 18 wav en carpeta. Estado puntual GB4: desintel voicebox-x-tpu RUNNING, pabloalboreda voicebox-x-cpu2 RUNNING. X efectivo al cierre: 21 RUNNING + 7 QUEUED (x-gpu) + 0 COMPLETE. Wav 894 en `audios/continuo-kaggle`, bytes 975,584,980 (sin cambio neto, mismos nombres anti-duplicado), RIFF 894/894, .part 0, markers 34, espera-descarga 0, cero wav de 0 bytes al cierre.
- Oleadas: W cerrada salvo gpu en cola (21C+7Q); X en curso (21R+7Q+0C; repush relanza cada COMPLETE tras descarga del vigilante); Y solo gpu QUEUED (3C+1Q). Sin push directo a Kaggle fuera del repush existente bajo lock `kaggle-testing`.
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

- Nota cuota: definición SDK (GPU total 21600s=6h); usada=0, reserved=0 en 8/8. w/x/y-gpu QUEUED, Kaggle sigue sin ceder GPU; cuota 0 no es ahorro, es cola sin asignar.
- Docs: ESTADO-GB.md + gb1/gb2/gb3/gb4 scripts/logs/json + gb-lsremote.txt en este commit, push con recibo ls-remote (hash en el reporte del coordinador).

Relevo GC: próximos COMPLETE entre los 21 X RUNNING / 7 X QUEUED (x-gpu); 0 COMPLETE pendientes de descarga, loops vigilante pid12815 / repush pid13589 sin duplicar (si muertos, relanzar setsid únicos). Ojo: si un COMPLETE tiene 18 wav previos sin marker, dejar que el vigilante descargue y verificar sha manifest 12/12 antes de darlo por cerrado. Y solo queda gpu QUEUED.
