# Coordinador FW VOICEBOX SOLO KAGGLE — cierre 04:06 MST Dec 18

**894 wav (sin netos nuevos, anti-duplicado). X 20 RUNNING + 8 QUEUED en censo FW1 (pabloalboreda voicebox-x-tpu COMPLETE→QUEUED relanzado por repush; FW4 puntual ya RUNNING, o sea X21R+7Q al cierre), 0 COMPLETE pendientes de descarga. Vigilante/repush vivos únicos, sin duplicar.**

- Relevo FV (894 wav, X20R+7Q+1C descargado sha 12/12, docs 8cf0d8a): recibo verificado FW, `git ls-remote https://github.com/PabloArboledai/voicebox-apk.git refs/heads/main` = `8cf0d8a772bc23e751022a2ed38378decb1ec37e`, rc=0 (`fw-lsremote.txt`), sin duplicar.
- Loops: vigilante pid9006 (`fc-vigilante.py`, CICLO 3 11:00 UTC) y repush pid13948 (`fc-repush-loop.sh`, REPUSH 3 11:00 UTC, `PUSH_DONE 28`), únicos vivos al cierre, no duplicados ni relanzados. El repush relanzó el COMPLETE de FV: pabloalboreda `voicebox-x-tpu` PUSH v16 + POST (11:00 UTC); marker retirado al relanzar (markers 35→34).
- Censo FW1 propio rc=0, 75/75 targets (W28+X28+Y4+kmap7+cuota8), quota_ok 8/8, 125.6 s, SDK solo lectura (`fw1-censo.py/.json/.log`): W 21 COMPLETE + 7 QUEUED (w-gpu); X 20 RUNNING + 8 QUEUED (7 x-gpu + pabloalboreda x-tpu relanzado) + 0 COMPLETE; Y fernandocarrerar cpu/cpu2/tpu COMPLETE, gpu QUEUED; kmap 7 ERROR solo lectura intacto, nunca tocado/cancelado. Diff vs FV1: solo pabloalboreda voicebox-x-tpu COMPLETE→QUEUED (cuota sin cambio).
- Descarga X COMPLETE: ninguno nuevo en la ventana FW. Barrido FW2 (`fw2-download.py/.log/.json`): 32 candidatos (Y4+X28), 0 COMPLETE sin marker, 0 pendientes reales. Verificación FW propia (`fw3-verify.py/.log/.json`): sha256 contra `manifest-x.json` 12/12 OK en pabloalboreda `voicebox-x-tpu` (descargado por el vigilante en FV, marker ya retirado por el relanzamiento), RIFF/WAVE, 18 wav en carpeta. Estado puntual FW4: pabloalboreda voicebox-x-tpu RUNNING. Wav 894 en `audios/continuo-kaggle`, bytes 975,584,980, RIFF 894/894, .part 0, markers 34, espera-descarga 0, cero wav de 0 bytes al cierre.
- Oleadas: W cerrada salvo gpu en cola (21C+7Q); X en curso (21R+7Q al cierre FW4; repush relanza cada COMPLETE tras descarga del vigilante); Y solo gpu QUEUED (3C+1Q). Sin push directo a Kaggle fuera del repush existente bajo lock `kaggle-testing`.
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
- Docs: ESTADO-FW.md + fw1/fw2/fw3/fw4 scripts/logs/json + fw-lsremote.txt en este commit, push con recibo ls-remote (hash en el reporte del coordinador).

Relevo FX: próximos COMPLETE entre los 21 X RUNNING / 7 X QUEUED (x-gpu); 0 COMPLETE pendientes, loops vigilante pid9006 / repush pid13948 sin duplicar (si muertos, relanzar setsid únicos). Ojo: si un COMPLETE tiene 18 wav previos sin marker, dejar que el vigilante descargue y verificar sha manifest 12/12 antes de darlo por cerrado. Y solo queda gpu QUEUED.
