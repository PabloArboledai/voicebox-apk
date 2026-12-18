# Coordinador FY VOICEBOX SOLO KAGGLE — cierre 04:52 MST Dec 18

**894 wav (sin netos nuevos, anti-duplicado). X 19 RUNNING + 7 QUEUED + 2 COMPLETE descargados y relanzados QUEUED por repush, 0 COMPLETE pendientes. Vigilante/repush vivos únicos, sin duplicar.**

- Relevo FX (894 wav, X21R+7Q, docs ffba7d3): recibo verificado FY, `git ls-remote https://github.com/PabloArboledai/voicebox-apk.git refs/heads/main` = `ffba7d3eccc3e8d7f224bdc41002cb533f2602f8`, rc=0 (`fy-lsremote.txt`), sin duplicar.
- Loops: vigilante pid9006/repush pid13948 vivos en la ventana (CICLO 6 11:35 UTC, REPUSH 5 11:41 UTC) murieron ~04:42-04:47 MST (restart runtime); relanzados únicos setsid al cierre: vigilante pid12815 (`fc-vigilante.py`, CICLO 0 11:50 UTC) y repush pid13589 (`fc-repush-loop.sh`, REPUSH 1 11:51 UTC), sin duplicar.
- Censo FY1 propio rc=0, 75/75 targets (W28+X28+Y4+kmap7+cuota8), quota_ok 8/8, 126.9 s, SDK solo lectura (`fy1-censo.py/.json/.log`): W 21 COMPLETE + 7 QUEUED (w-gpu); X 19 RUNNING + 7 QUEUED (x-gpu) + 2 COMPLETE; Y fernandocarrerar cpu/cpu2/tpu COMPLETE, gpu QUEUED; kmap 7 ERROR solo lectura intacto, nunca tocado/cancelado. Diff vs FX1: felipeoctavi0 voicebox-x-cpu2 RUNNING→COMPLETE y pabloalboreda voicebox-x-cpu RUNNING→COMPLETE (cuota sin cambio).
- Descarga X COMPLETE: 2 nuevos en la ventana FY, descargados por el vigilante (felipeoctavi0 voicebox-x-cpu2 DL 11:25 UTC CICLO 5; pabloalboreda voicebox-x-cpu DL 11:37 UTC CICLO 6), sin descarga duplicada. Barrido FY2 (`fy2-download.py/.log/.json`): 32 candidatos (Y4+X28), 2 COMPLETE sin marker ya con 18 wav en destino, 0 pendientes reales de descarga. Verificación FY propia (`fy3-verify.py/.log/.json`): sha256 contra `manifest-x.json` 12/12 OK en felipeoctavi0 `voicebox-x-cpu2` y 12/12 OK en pabloalboreda `voicebox-x-cpu`, RIFF/WAVE, 18 wav en cada carpeta. Estado puntual FY4 post-repush: ambos QUEUED (relanzados en REPUSH 5 11:41 UTC, markers 36→34 al relanzar). Wav 894 en `audios/continuo-kaggle`, bytes 975,584,980 (sin cambio neto, mismos nombres anti-duplicado), RIFF 894/894, .part 0, markers 34, espera-descarga 0, cero wav de 0 bytes al cierre.
- Oleadas: W cerrada salvo gpu en cola (21C+7Q); X en curso (19R+7Q+2 relanzados QUEUED tras COMPLETE; repush relanza cada COMPLETE tras descarga del vigilante); Y solo gpu QUEUED (3C+1Q). Sin push directo a Kaggle fuera del repush existente bajo lock `kaggle-testing`.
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
- Docs: ESTADO-FY.md + fy1/fy2/fy3/fy4 scripts/logs/json + fy-lsremote.txt en este commit, push con recibo ls-remote (hash en el reporte del coordinador).

Relevo FZ: próximos COMPLETE entre los 19 X RUNNING / 7 X QUEUED (x-gpu) / 2 relanzados QUEUED (felipeoctavi0 x-cpu2, pabloalboreda x-cpu); 0 COMPLETE pendientes, loops vigilante pid12815 / repush pid13589 sin duplicar (si muertos, relanzar setsid únicos). Ojo: si un COMPLETE tiene 18 wav previos sin marker, dejar que el vigilante descargue y verificar sha manifest 12/12 antes de darlo por cerrado. Y solo queda gpu QUEUED.
