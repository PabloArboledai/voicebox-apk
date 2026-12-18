# Coordinador FM VOICEBOX SOLO KAGGLE — cierre 00:08 MST Dec 18

**894 wav (sin netos nuevos: 1 X COMPLETE descargado sobre los mismos 18 nombres, anti-duplicado). X 20 RUNNING + 7 QUEUED (x-gpu) + 1 COMPLETE ya descargado. Vigilante/repush únicos vivos al cierre.**

- Relevo FL (894 wav, X21R+7Q, docs fea44ff): recibo verificado FM, `git ls-remote https://github.com/PabloArboledai/voicebox-apk.git refs/heads/main` = `fea44ffe8148174be1a21cf70b2dc18533f76131`, rc=0 (`fm-lsremote.txt`), sin duplicar.
- Loops: vigilante pid27237 (`fc-vigilante.py`) y repush pid27273 (`fc-repush-loop.sh`) únicos vivos durante todo FM, no duplicados ni relanzados. Repush último `PUSH_DONE 28`; su siguiente ciclo debe relanzar desintel `voicebox-x-tpu` ya descargado (en FM aún no corrió ese ciclo, log sin cambio desde 06:55 UTC).
- Censo FM1 propio rc=0, 75/75 targets (W28+X28+Y4+kmap7+cuota8), quota_ok 8/8, 143.9 s, SDK solo lectura (`fm1-censo.py/.json/.log`): W 21 COMPLETE + 7 QUEUED (w-gpu); X 20 RUNNING + 7 QUEUED (x-gpu) + 1 COMPLETE; Y fernandocarrerar cpu/cpu2/tpu COMPLETE, gpu QUEUED; kmap 7 ERROR solo lectura intacto, nunca tocado/cancelado. Diff vs FL1: solo `desintel voicebox-x-tpu RUNNING -> COMPLETE`; cuota sin cambio.
- Descarga X COMPLETE: desintel `voicebox-x-tpu` completó en FM; el vigilante lo bajó a destino (`.espera-descarga` 06:54 UTC, marker `.descargado` 07:02 UTC, sin duplicar descarga propia). Verificación FM propia: sha256 contra `manifest-x.json` 12/12 OK, RIFF/WAVE en destino. Barrido FM2 (`fm2-download.py/.log/.json`): 32 candidatos (Y4+X28), 0 COMPLETE sin marker, 0 pendientes de descarga. Wav 894 en `audios/continuo-kaggle`, bytes 975,584,980, RIFF 894/894, .part 0, markers 35 (34 FL + 1 FM), espera-descarga 1 residual junto al marker de desintel x-tpu, cero wav de 0 bytes al cierre.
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
| descargaintelectual7 | 0s | 21600s/21600s (6h) | 0s | 72000s/21600s (20h) | 2026-12-19 |

- Nota cuota: definición SDK (GPU total 21600s=6h); usada=0 y reserved=0 en 8/8. w/x/y-gpu QUEUED, Kaggle sigue sin ceder GPU; cuota 0 no es ahorro, es cola sin asignar.
- Docs: ESTADO-FM.md + fm1/fm2 scripts/logs/json + fm-lsremote.txt en este commit, push con recibo ls-remote (hash en el reporte del coordinador).

Relevo FN: próximos COMPLETE entre los 20 X RUNNING / 7 X QUEUED (x-gpu); sin COMPLETE pendientes de descarga al cierre (markers 35, espera residual 1 con marker), loops vigilante pid27237 / repush pid27273 sin duplicar (si muertos, relanzar setsid únicos). Confirmar que repush relanzó desintel x-tpu. Ojo: si un COMPLETE tiene 18 wav previos sin marker, dejar que el vigilante descargue y verificar sha manifest 12/12 antes de darlo por cerrado. Y solo queda gpu QUEUED.
