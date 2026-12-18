# Coordinador GA VOICEBOX SOLO KAGGLE — cierre 06:04 MST Dec 18

**894 wav (sin netos nuevos, anti-duplicado). X 20 RUNNING + 7 QUEUED (x-gpu) + 1 COMPLETE descargado (pabloalboreda x-cpu2, sha 12/12), 0 COMPLETE pendientes de descarga. Vigilante/repush vivos únicos, sin duplicar.**

- Relevo FZ (894 wav, X20R+7Q+1C descargado, docs 1cfac1b): recibo verificado GA, `git ls-remote https://github.com/PabloArboledai/voicebox-apk.git refs/heads/main` = `1cfac1bb0a476c5b7b9332a8c0ceffefe5225ee3`, rc=0 (`ga-lsremote.txt`), sin duplicar.
- Loops: vigilante pid12815 (`fc-vigilante.py`, CICLO 5 12:58 UTC) y repush pid13589 (`fc-repush-loop.sh`, REPUSH 4 12:54 UTC PUSH_DONE 28), únicos vivos al cierre, no duplicados ni relanzados.
- Censo GA1 propio rc=0, 75/75 targets (W28+X28+Y4+kmap7+cuota8), quota_ok 8/8, 150.2 s, SDK solo lectura (`ga1-censo.py/.json/.log`): W 21 COMPLETE + 7 QUEUED (w-gpu); X al censo 18 RUNNING + 9 QUEUED (7 x-gpu + 2 recién relanzados) + 1 COMPLETE; Y fernandocarrerar cpu/cpu2/tpu COMPLETE, gpu QUEUED; kmap 7 ERROR solo lectura intacto, nunca tocado/cancelado. Diff vs FZ1: descargaintelectual voicebox-x-cpu RUNNING→QUEUED y felipeoctavi0 voicebox-x-tpu RUNNING→QUEUED (COMPLETE descargados y relanzados por REPUSH 4, ya RUNNING en GA4), eduardolicatero voicebox-x-tpu COMPLETE→RUNNING (relanzado REPUSH 3), pabloalboreda voicebox-x-cpu2 RUNNING→COMPLETE (cuota sin cambio).
- Descarga X COMPLETE: 3 nuevos en la ventana GA, descargados por el vigilante sin descarga duplicada: descargaintelectual voicebox-x-cpu DL 12:35 UTC CICLO 3, felipeoctavi0 voicebox-x-tpu DL 12:47 UTC CICLO 4, pabloalboreda voicebox-x-cpu2 DL 12:59 UTC CICLO 5 (marker `.descargado` presente; los 2 primeros ya sin marker por relanzados en REPUSH 4). Barrido GA2 (`ga2-download.py/.log/.json`): 32 candidatos (Y4+X28), 1 COMPLETE sin marker al barrido (pabloalboreda x-cpu2, descargado minutos después por el vigilante), 0 pendientes reales de descarga. Verificación GA propia (`ga3-verify.py/.log/.json`): sha256 contra `manifest-x.json` 12/12 OK en los 3 (descargaintelectual x-cpu, felipeoctavi0 x-tpu, pabloalboreda x-cpu2), RIFF/WAVE, 18 wav por carpeta. Estado puntual GA4: pabloalboreda voicebox-x-cpu2 COMPLETE (descargado, pendiente de relanzar por repush), descargaintelectual voicebox-x-cpu RUNNING, felipeoctavi0 voicebox-x-tpu RUNNING, eduardolicatero voicebox-x-tpu RUNNING. X efectivo al cierre: 20 RUNNING + 7 QUEUED (x-gpu) + 1 COMPLETE descargado. Wav 894 en `audios/continuo-kaggle`, bytes 975,584,980 (sin cambio neto, mismos nombres anti-duplicado), RIFF 894/894, .part 0, markers 35, espera-descarga 0, cero wav de 0 bytes al cierre.
- Oleadas: W cerrada salvo gpu en cola (21C+7Q); X en curso (20R+7Q+1C descargado; repush relanza cada COMPLETE tras descarga del vigilante); Y solo gpu QUEUED (3C+1Q). Sin push directo a Kaggle fuera del repush existente bajo lock `kaggle-testing`.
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
- Docs: ESTADO-GA.md + ga1/ga2/ga3/ga4 scripts/logs/json + ga-lsremote.txt en este commit, push con recibo ls-remote (hash en el reporte del coordinador).

Relevo GB: próximos COMPLETE entre los 20 X RUNNING / 7 X QUEUED (x-gpu) / pabloalboreda x-cpu2 COMPLETE descargado pendiente de relanzar por repush; 0 COMPLETE pendientes de descarga, loops vigilante pid12815 / repush pid13589 sin duplicar (si muertos, relanzar setsid únicos). Ojo: si un COMPLETE tiene 18 wav previos sin marker, dejar que el vigilante descargue y verificar sha manifest 12/12 antes de darlo por cerrado. Y solo queda gpu QUEUED.
