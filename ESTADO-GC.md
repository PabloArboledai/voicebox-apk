# Coordinador GC VOICEBOX SOLO KAGGLE — cierre 07:03 MST Dec 18

**894 wav (sin netos nuevos, anti-duplicado). X 20 RUNNING + 7 QUEUED (x-gpu) + 1 COMPLETE descargado (eduardolicatero x-cpu, sha 12/12), 0 COMPLETE pendientes de descarga. Loops muertos al relevo y relanzados setsid únicos: vigilante pid11121, repush pid11122.**

- Relevo GB (894 wav, X21R+7Q+0C, docs aa0be9b): recibo verificado GC, main = `aa0be9ba66359f20b81f77978d9e2d2959d02542` vía API GitHub (`gc-lsremote.txt`); `git ls-remote` dio timeout 30 s y 90 s (red lenta), por eso la verificación fue por API, sin duplicar.
- Loops: al relevo vigilante pid12815 y repush pid13589 estaban muertos (vigilante último log 13:45:54 UTC CICLO 8, repush PUSH_DONE 28 REPUSH 6 13:35 UTC). Relanzados setsid únicos 13:53 UTC: vigilante pid11121 (`fc-vigilante.py`, CICLO 0 13:53:54 UTC, log `fc-vigilante.log`) y repush pid11122 (`fc-repush-loop.sh`, REPUSH 1 13:53:53 UTC PUSH_DONE 28; ojo: su log nuevo va a `~/fc-repush.log` por cwd, copiado a `fc-repush.log` al cierre GC). No duplicados.
- Censo GC1 propio rc=0 tras un primer intento timeout 280 s (API Kaggle lenta), 75/75 targets (W28+X28+Y4+kmap7+cuota8), quota_ok 8/8, 197.3 s, SDK solo lectura (`gc1-censo.py/.json/.log`): W 21 COMPLETE + 7 QUEUED (w-gpu); X al censo 19 RUNNING + 7 QUEUED (x-gpu) + 2 COMPLETE (eduardolicatero x-cpu y x-cpu2); Y fernandocarrerar cpu/cpu2/tpu COMPLETE, gpu QUEUED; kmap 7 ERROR solo lectura intacto, nunca tocado/cancelado. Diff vs GB1: desintel voicebox-x-tpu QUEUED→RUNNING, eduardolicatero voicebox-x-cpu RUNNING→COMPLETE, eduardolicatero voicebox-x-cpu2 RUNNING→COMPLETE, pabloalboreda voicebox-x-cpu2 QUEUED→RUNNING (cuota sin cambio).
- Descarga X COMPLETE: 2 nuevos en la ventana GC, descargados por el vigilante sin descarga duplicada: eduardolicatero voicebox-x-cpu2 DL 13:44:09 UTC CICLO 8 (467.8 s) y eduardolicatero voicebox-x-cpu DL 14:00:57 UTC CICLO 0 relanzado (377.5 s, marker `.descargado` presente). Barrido GC2 (`gc2-download.py/.log/.json`): 32 candidatos (Y4+X28), 1 COMPLETE sin marker al barrido (eduardolicatero x-cpu, descargado minutos después por el vigilante), 0 pendientes reales de descarga. Verificación GC propia (`gc3-verify.py/.log/.json`): sha256 contra `manifest-x.json` 12/12 OK en los 2 (eduardolicatero x-cpu2 marker ya retirado por repush, x-cpu marker presente), RIFF/WAVE, 18 wav por carpeta. Estado puntual GC4: eduardolicatero voicebox-x-cpu COMPLETE (descargado, pendiente de relanzar por repush), eduardolicatero voicebox-x-cpu2 RUNNING (relanzado REPUSH 1). X efectivo al cierre: 20 RUNNING + 7 QUEUED (x-gpu) + 1 COMPLETE descargado. Wav 894 en `audios/continuo-kaggle`, bytes 975,584,980 (sin cambio neto, mismos nombres anti-duplicado), RIFF 894/894, .part 0, markers 35, espera-descarga 1 (eduardolicatero-voicebox-x-cpu), cero wav de 0 bytes al cierre.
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
- Docs: ESTADO-GC.md + gc1/gc2/gc3/gc4 scripts/logs/json + gc-lsremote.txt en este commit, push con recibo (hash en el reporte del coordinador).

Relevo GD: próximos COMPLETE entre los 20 X RUNNING / 7 X QUEUED (x-gpu) / eduardolicatero x-cpu COMPLETE descargado pendiente de relanzar por repush; 0 COMPLETE pendientes de descarga, loops vigilante pid11121 / repush pid11122 sin duplicar (si muertos, relanzar setsid únicos; log repush nuevo en `~/fc-repush.log`). Ojo: si un COMPLETE tiene 18 wav previos sin marker, dejar que el vigilante descargue y verificar sha manifest 12/12 antes de darlo por cerrado. Y solo queda gpu QUEUED.
