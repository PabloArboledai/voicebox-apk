# Coordinador FV VOICEBOX SOLO KAGGLE — cierre 03:52 MST Dec 18

**894 wav (sin netos nuevos, anti-duplicado: 1 COMPLETE X nuevo descargado sobrescribe nombres previos). X 20 RUNNING + 7 QUEUED + 1 COMPLETE descargado. Vigilante/repush vivos únicos, sin duplicar.**

- Relevo FU (894 wav, X19R+7Q+2C descargados, docs 785dbd6): recibo verificado FV, `git ls-remote https://github.com/PabloArboledai/voicebox-apk.git refs/heads/main` = `785dbd67595406f5e38c3c0f7261996a37d7e891`, rc=0 (`fv-lsremote.txt`), sin duplicar.
- Loops: vigilante pid9006 (`fc-vigilante.py`, CICLO 2 10:48 UTC) y repush pid13948 (`fc-repush-loop.sh`, `PUSH_DONE 28`), únicos vivos al cierre, no duplicados ni relanzados. El repush ya relanzó los 2 COMPLETE de FU: felipeoctavi0 `voicebox-x-cpu` POST RUNNING y desintel `voicebox-x-cpu2` PUSH v12 + POST RUNNING; markers/espera retirados al relanzar.
- Censo FV1 propio rc=0, 75/75 targets (W28+X28+Y4+kmap7+cuota8), quota_ok 8/8, 123.9 s, SDK solo lectura (`fv1-censo.py/.json/.log`): W 21 COMPLETE + 7 QUEUED (w-gpu); X 20 RUNNING + 7 QUEUED (x-gpu) + 1 COMPLETE; Y fernandocarrerar cpu/cpu2/tpu COMPLETE, gpu QUEUED; kmap 7 ERROR solo lectura intacto, nunca tocado/cancelado. Diff vs FU1: desintel voicebox-x-cpu2 COMPLETE→RUNNING, felipeoctavi0 voicebox-x-cpu COMPLETE→RUNNING (relanzados por repush), pabloalboreda voicebox-x-tpu RUNNING→COMPLETE (cuota sin cambio).
- Descarga X COMPLETE: pabloalboreda `voicebox-x-tpu` tenía 18 wav previos sin marker; el vigilante lo descargó en CICLO 2 (DL rc=0 82.5 s 10:49 UTC), marker `.descargado` en destino. Barrido FV2 (`fv2-download.py/.log/.json`): 32 candidatos (Y4+X28), 0 COMPLETE sin marker tras la descarga, 0 pendientes reales. Verificación FV propia (`fv3-verify.py/.log/.json`): sha256 contra `manifest-x.json` 12/12 OK en pabloalboreda `voicebox-x-tpu`, RIFF/WAVE y marker en destino, 18 wav en carpeta. Estado puntual FV4: pabloalboreda voicebox-x-tpu sigue COMPLETE (repush lo relanzará en su próxima pasada, marker presente); felipeoctavi0 voicebox-x-cpu y desintel voicebox-x-cpu2 RUNNING. Wav 894 en `audios/continuo-kaggle`, bytes 975,584,980, RIFF 894/894, .part 0, markers 35, espera-descarga 0, cero wav de 0 bytes al cierre.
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
- Docs: ESTADO-FV.md + fv1/fv2/fv3/fv4 scripts/logs/json + fv-lsremote.txt en este commit, push con recibo ls-remote (hash en el reporte del coordinador).

Relevo FW: próximos COMPLETE entre los 20 X RUNNING / 7 X QUEUED (x-gpu); 1 COMPLETE ya descargado con marker (pabloalboreda voicebox-x-tpu) espera relanzamiento del repush, loops vigilante pid9006 / repush pid13948 sin duplicar (si muertos, relanzar setsid únicos). Ojo: si un COMPLETE tiene 18 wav previos sin marker, dejar que el vigilante descargue y verificar sha manifest 12/12 antes de darlo por cerrado. Y solo queda gpu QUEUED.
