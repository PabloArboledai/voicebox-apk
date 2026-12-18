# Coordinador FS VOICEBOX SOLO KAGGLE — cierre 02:41 MST Dec 18

**894 wav (sin netos nuevos, anti-duplicado). X 21 RUNNING + 7 QUEUED + 0 COMPLETE: miguelmartinez119 `voicebox-x-cpu` COMPLETE de FR ya relanzado por repush (REPUSH 6 09:37 UTC, PUSH v11, POST RUNNING). Vigilante/repush únicos vivos al cierre, sin duplicar.**

- Relevo FR (894 wav, X20R+7Q+1C al cierre FR, docs a93b7a5): recibo verificado FS, `git ls-remote https://github.com/PabloArboledai/voicebox-apk.git refs/heads/main` = `a93b7a51e8ce850c2dd34fc9a4b4c5b85ce9f37a`, rc=0 (`fs-lsremote.txt`), sin duplicar.
- Loops: vigilante pid2901 (`fc-vigilante.py`, CICLO 8 09:35 UTC) y repush pid3267 (`fc-repush-loop.sh`, REPUSH 6 09:37 UTC, `PUSH_DONE 28`), únicos vivos al cierre, no duplicados ni relanzados en FS. REPUSH 6 relanzó miguelmartinez119 `voicebox-x-cpu` PUSH v11 (POST status RUNNING); el resto de X ya RUNNING o x-gpu QUEUED.
- Censo FS1 propio rc=0, 75/75 targets (W28+X28+Y4+kmap7+cuota8), quota_ok 8/8, 124.5 s, SDK solo lectura (`fs1-censo.py/.json/.log`): W 21 COMPLETE + 7 QUEUED (w-gpu); X 21 RUNNING + 7 QUEUED (x-gpu) + 0 COMPLETE; Y fernandocarrerar cpu/cpu2/tpu COMPLETE, gpu QUEUED; kmap 7 ERROR solo lectura intacto, nunca tocado/cancelado. Diff vs FR1: `desintel voicebox-x-cpu QUEUED -> RUNNING`, `miguelmartinez119 voicebox-x-cpu COMPLETE -> RUNNING`, `descargaintelectual7 voicebox-x-cpu QUEUED -> RUNNING`; cuota sin cambio. Nota: el diff se recalculó contra `fr1-censo.json` y quedó en `fs1-censo.json`/`DIFF_CORREGIDO_vs_fr1` del log (la primera corrida apuntaba mal el archivo previo).
- Descarga X COMPLETE: sin COMPLETE nuevo en ventana FS; el COMPLETE heredado de FR (miguelmartinez119 `voicebox-x-cpu`, descargado por vigilante ciclo 7 09:25 UTC) quedó relanzado en REPUSH 6. Verificación FS propia (`fs3-verify.py/.log/.json`): sha256 contra `manifest-x.json` 12/12 OK en descargaintelectual7 y miguelmartinez119 `voicebox-x-cpu`, RIFF/WAVE en destino (marker ya retirado al relanzar, por eso marker=False). Barrido FS2 (`fs2-download.py/.log/.json`): 32 candidatos (Y4+X28), 0 COMPLETE sin marker, 0 pendientes reales de descarga al cierre. Wav 894 en `audios/continuo-kaggle`, bytes 975,584,980, RIFF 894/894, .part 0, markers 34 (igual que censo FR1; el texto FR decía 35), espera-descarga 0, cero wav de 0 bytes al cierre.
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
- Docs: ESTADO-FS.md + fs1/fs2/fs3/fs4 scripts/logs/json + fs-lsremote.txt en este commit, push con recibo ls-remote (hash en el reporte del coordinador).

Relevo FT: próximos COMPLETE entre los 21 X RUNNING / 7 X QUEUED (x-gpu); sin COMPLETE pendientes de descarga al cierre, loops vigilante pid2901 / repush pid3267 sin duplicar (si muertos, relanzar setsid únicos). Ojo: si un COMPLETE tiene 18 wav previos sin marker, dejar que el vigilante descargue y verificar sha manifest 12/12 antes de darlo por cerrado. Y solo queda gpu QUEUED.
