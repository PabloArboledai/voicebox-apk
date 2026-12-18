# Coordinador FU VOICEBOX SOLO KAGGLE — cierre 03:26 MST Dec 18

**894 wav (sin netos nuevos, anti-duplicado: 2 COMPLETE X descargados sobrescriben nombres previos). X 19 RUNNING + 7 QUEUED + 2 COMPLETE descargados. Vigilante/repush relanzados únicos tras reinicio VM, vivos al cierre.**

- Relevo FT (894 wav, X21R+7Q+0C al cierre FT, docs 61fa0c4): recibo verificado FU, `git ls-remote https://github.com/PabloArboledai/voicebox-apk.git refs/heads/main` = `61fa0c485f46fb218371bd25ee179fbdb6a5f796`, rc=0 (`fu-lsremote.txt`), sin duplicar.
- Loops: al relevo estaban muertos (VM reiniciada ~10:07 UTC; últimos logs 10:00/09:59 UTC). Relanzados setsid únicos en FU: vigilante pid9006 (`fc-vigilante.py`, CICLO 0 10:16 UTC) y repush pid13948 (`fc-repush-loop.sh`, REPUSH 1 10:17 UTC, `PUSH_DONE 28`), únicos vivos al cierre, no duplicados.
- Censo FU1 propio rc=0, 75/75 targets (W28+X28+Y4+kmap7+cuota8), quota_ok 8/8, 160.8 s, SDK solo lectura (`fu1-censo.py/.json/.log`): W 21 COMPLETE + 7 QUEUED (w-gpu); X 19 RUNNING + 7 QUEUED (x-gpu) + 2 COMPLETE; Y fernandocarrerar cpu/cpu2/tpu COMPLETE, gpu QUEUED; kmap 7 ERROR solo lectura intacto, nunca tocado/cancelado. Diff vs FT1: desintel voicebox-x-cpu2 RUNNING→COMPLETE, felipeoctavi0 voicebox-x-cpu RUNNING→COMPLETE (cuota sin cambio).
- Descarga X COMPLETE: vigilante descargó ambos en CICLO 0 (felipeoctavi0 voicebox-x-cpu DL rc=0 411.0 s 10:23 UTC; desintel voicebox-x-cpu2 DL rc=0 378.6 s 10:23 UTC), marker `.descargado` en ambos. Barrido FU2 (`fu2-download.py/.log/.json`): 32 candidatos (Y4+X28), 0 COMPLETE sin marker, 0 pendientes reales de descarga al cierre. Verificación FU propia (`fu3-verify.py/.log/.json`): sha256 contra `manifest-x.json` 12/12 OK en felipeoctavi0 `voicebox-x-cpu` y desintel `voicebox-x-cpu2`, RIFF/WAVE y marker en destino, 18 wav por carpeta. Estado puntual FU4: ambos siguen COMPLETE (repush los relanzará en su próxima pasada, marker presente). Wav 894 en `audios/continuo-kaggle`, bytes 975,584,980, RIFF 894/894, .part 0, markers 36, espera-descarga 2 (los 2 COMPLETE ya descargados, se retiran al relanzar), cero wav de 0 bytes al cierre.
- Oleadas: W cerrada salvo gpu en cola (21C+7Q); X en curso (19R+7Q+2C descargados; repush relanza cada COMPLETE tras descarga del vigilante); Y solo gpu QUEUED (3C+1Q). Sin push directo a Kaggle fuera del repush existente bajo lock `kaggle-testing`.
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
- Docs: ESTADO-FU.md + fu1/fu2/fu3/fu4 scripts/logs/json + fu-lsremote.txt en este commit, push con recibo ls-remote (hash en el reporte del coordinador).

Relevo FV: próximos COMPLETE entre los 19 X RUNNING / 7 X QUEUED (x-gpu); 2 COMPLETE ya descargados con marker esperan relanzamiento del repush, loops vigilante pid9006 / repush pid13948 sin duplicar (si muertos, relanzar setsid únicos). Ojo: si un COMPLETE tiene 18 wav previos sin marker, dejar que el vigilante descargue y verificar sha manifest 12/12 antes de darlo por cerrado. Y solo queda gpu QUEUED.
