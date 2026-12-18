# Coordinador FZ VOICEBOX SOLO KAGGLE — cierre 05:33 MST Dec 18

**894 wav (sin netos nuevos, anti-duplicado). X 20 RUNNING + 7 QUEUED (x-gpu) + 1 COMPLETE descargado (eduardolicatero x-tpu, sha 12/12), 0 COMPLETE pendientes de descarga. Vigilante/repush vivos únicos, sin duplicar.**

- Relevo FY (894 wav, X19R+7Q+2 relanzados QUEUED, docs 54d323d): recibo verificado FZ, `git ls-remote https://github.com/PabloArboledai/voicebox-apk.git refs/heads/main` = `54d323def441831b54ba371f8b26d95dd5a509eb`, rc=0 (`fz-lsremote.txt`), sin duplicar.
- Loops: vigilante pid12815 (`fc-vigilante.py`, CICLO 3 12:33 UTC) y repush pid13589 (`fc-repush-loop.sh`, REPUSH 3 12:33 UTC en curso; REPUSH 2 12:12 UTC PUSH_DONE 28), únicos vivos al cierre, no duplicados ni relanzados.
- Censo FZ1 propio rc=0, 75/75 targets (W28+X28+Y4+kmap7+cuota8), quota_ok 8/8, 152.5 s, SDK solo lectura (`fz1-censo.py/.json/.log`): W 21 COMPLETE + 7 QUEUED (w-gpu); X 20 RUNNING + 7 QUEUED (x-gpu) + 1 COMPLETE; Y fernandocarrerar cpu/cpu2/tpu COMPLETE, gpu QUEUED; kmap 7 ERROR solo lectura intacto, nunca tocado/cancelado. Diff vs FY1: felipeoctavi0 voicebox-x-cpu2 COMPLETE→RUNNING y pabloalboreda voicebox-x-cpu COMPLETE→RUNNING (relanzados FY ya corriendo), eduardolicatero voicebox-x-tpu RUNNING→COMPLETE (cuota sin cambio).
- Descarga X COMPLETE: 1 nuevo en la ventana FZ, descargado por el vigilante (eduardolicatero voicebox-x-tpu DL 12:23 UTC CICLO 2, marker `.descargado` presente), sin descarga duplicada. Barrido FZ2 (`fz2-download.py/.log/.json`): 32 candidatos (Y4+X28), 0 COMPLETE sin marker, 0 pendientes reales de descarga. Verificación FZ propia (`fz3-verify.py/.log/.json`): sha256 contra `manifest-x.json` 12/12 OK en eduardolicatero `voicebox-x-tpu`, RIFF/WAVE, 18 wav en carpeta, marker True. Estado puntual FZ4: eduardolicatero voicebox-x-tpu COMPLETE (descargado, pendiente de relanzar por repush en REPUSH 3 en curso), felipeoctavi0 voicebox-x-cpu2 RUNNING, pabloalboreda voicebox-x-cpu RUNNING. Wav 894 en `audios/continuo-kaggle`, bytes 975,584,980 (sin cambio neto, mismos nombres anti-duplicado), RIFF 894/894, .part 0, markers 35, espera-descarga 0, cero wav de 0 bytes al cierre.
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
- Docs: ESTADO-FZ.md + fz1/fz2/fz3/fz4 scripts/logs/json + fz-lsremote.txt en este commit, push con recibo ls-remote (hash en el reporte del coordinador).

Relevo GA: próximos COMPLETE entre los 20 X RUNNING / 7 X QUEUED (x-gpu) / eduardolicatero x-tpu COMPLETE descargado pendiente de relanzar por repush (REPUSH 3 en curso al cierre); 0 COMPLETE pendientes de descarga, loops vigilante pid12815 / repush pid13589 sin duplicar (si muertos, relanzar setsid únicos). Ojo: si un COMPLETE tiene 18 wav previos sin marker, dejar que el vigilante descargue y verificar sha manifest 12/12 antes de darlo por cerrado. Y solo queda gpu QUEUED.
