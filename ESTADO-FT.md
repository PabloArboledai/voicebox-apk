# Coordinador FT VOICEBOX SOLO KAGGLE — cierre 03:01 MST Dec 18

**894 wav (sin netos nuevos, anti-duplicado). X 21 RUNNING + 7 QUEUED + 0 COMPLETE, sin cambio vs FS. Vigilante/repush únicos vivos al cierre, sin duplicar.**

- Relevo FS (894 wav, X21R+7Q+0C al cierre FS, docs 5c5219a): recibo verificado FT, `git ls-remote https://github.com/PabloArboledai/voicebox-apk.git refs/heads/main` = `5c5219ab71e5afb64304cea9a79502cbecb6b035`, rc=0 (`ft-lsremote.txt`), sin duplicar.
- Loops: vigilante pid2901 (`fc-vigilante.py`, CICLO 10 09:58 UTC) y repush pid3267 (`fc-repush-loop.sh`, REPUSH 7 09:58 UTC, `PUSH_DONE 28`), únicos vivos al cierre, no duplicados ni relanzados en FT.
- Censo FT1 propio rc=0, 75/75 targets (W28+X28+Y4+kmap7+cuota8), quota_ok 8/8, 148.4 s, SDK solo lectura (`ft1-censo.py/.json/.log`): W 21 COMPLETE + 7 QUEUED (w-gpu); X 21 RUNNING + 7 QUEUED (x-gpu) + 0 COMPLETE; Y fernandocarrerar cpu/cpu2/tpu COMPLETE, gpu QUEUED; kmap 7 ERROR solo lectura intacto, nunca tocado/cancelado. Diff vs FS1: [] (sin cambios de estado; cuota sin cambio).
- Descarga X COMPLETE: sin COMPLETE nuevo en ventana FT, nada pendiente de descarga. Barrido FT2 (`ft2-download.py/.log/.json`): 32 candidatos (Y4+X28), 0 COMPLETE sin marker, 0 pendientes reales de descarga al cierre. Verificación FT propia (`ft3-verify.py/.log/.json`): sha256 contra `manifest-x.json` 12/12 OK en descargaintelectual7 y miguelmartinez119 `voicebox-x-cpu` (últimos COMPLETE descargados, ya relanzados RUNNING según FT4), RIFF/WAVE en destino (marker ya retirado al relanzar, por eso marker=False). Wav 894 en `audios/continuo-kaggle`, bytes 975,584,980, RIFF 894/894, .part 0, markers 34, espera-descarga 0, cero wav de 0 bytes al cierre.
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
- Docs: ESTADO-FT.md + ft1/ft2/ft3/ft4 scripts/logs/json + ft-lsremote.txt en este commit, push con recibo ls-remote (hash en el reporte del coordinador).

Relevo FU: próximos COMPLETE entre los 21 X RUNNING / 7 X QUEUED (x-gpu); sin COMPLETE pendientes de descarga al cierre, loops vigilante pid2901 / repush pid3267 sin duplicar (si muertos, relanzar setsid únicos). Ojo: si un COMPLETE tiene 18 wav previos sin marker, dejar que el vigilante descargue y verificar sha manifest 12/12 antes de darlo por cerrado. Y solo queda gpu QUEUED.
