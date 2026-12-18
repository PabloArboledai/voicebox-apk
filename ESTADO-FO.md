# Coordinador FO VOICEBOX SOLO KAGGLE — cierre 01:00 MST Dec 18

**894 wav (sin netos nuevos: 2 X COMPLETE descargados sobre los mismos 18 nombres, anti-duplicado). X 19 RUNNING + 8 QUEUED + 1 COMPLETE en censo, 21R+7Q al cierre tras relanzamientos verificados. Vigilante/repush únicos vivos al cierre (relanzados tras restart de runtime).**

- Relevo FN (894 wav, X21R+7Q, docs 7d1fe29): recibo verificado FO, `git ls-remote https://github.com/PabloArboledai/voicebox-apk.git refs/heads/main` = `7d1fe297c94df8889a79541dbd0ff7618fdc3733`, rc=0 (`fo-lsremote.txt`), sin duplicar.
- Loops: vigilante pid27237 / repush pid27273 de FN murieron en un restart de runtime (~00:49 MST, también interrumpió el primer intento de censo FO1). Relanzados únicos setsid en FO: vigilante pid2901 (`fc-vigilante.py`, CICLO 0 07:51 UTC) y repush pid3267 (`fc-repush-loop.sh`, REPUSH 1 07:52 UTC, `PUSH_DONE 28`), únicos vivos al cierre, no duplicados. Repush relanzó miguelmartinez119 `voicebox-x-cpu2` PUSH v13 y eduardolicatero `voicebox-x-cpu2` PUSH v12, ambos ya descargados.
- Censo FO1 propio rc=0, 75/75 targets (W28+X28+Y4+kmap7+cuota8), quota_ok 8/8, 195.5 s, SDK solo lectura (`fo1-censo.py/.json/.log`): W 21 COMPLETE + 7 QUEUED (w-gpu); X 19 RUNNING + 8 QUEUED + 1 COMPLETE; Y fernandocarrerar cpu/cpu2/tpu COMPLETE, gpu QUEUED; kmap 7 ERROR solo lectura intacto, nunca tocado/cancelado. Diff vs FN1: `descargaintelectual voicebox-x-cpu2 COMPLETE -> RUNNING` (relanzado en FN), `eduardolicatero voicebox-x-cpu2 RUNNING -> COMPLETE` y `miguelmartinez119 voicebox-x-cpu2 RUNNING -> QUEUED` (relanzado); cuota sin cambio. Verificación puntual post-censo: eduardolicatero y miguelmartinez119 `voicebox-x-cpu2` RUNNING, con lo que X queda 21R+7Q (x-gpu) al cierre.
- Descarga X COMPLETE: eduardolicatero `voicebox-x-cpu2` (DL rc=0 07:39 UTC) y miguelmartinez119 `voicebox-x-cpu2` (DL rc=0 07:39 UTC) completaron y el vigilante los bajó a destino sin duplicar descarga propia. Verificación FO propia (`fo3-verify.py/.log/.json`): sha256 contra `manifest-x.json` 12/12 OK en ambos, RIFF/WAVE en destino (marker ya retirado por el repush al relanzar). Barrido FO2 (`fo2-download.py/.log/.json`): 32 candidatos (Y4+X28), 1 COMPLETE sin marker en censo (eduardolicatero x-cpu2, ya descargado y relanzado RUNNING), 0 pendientes reales al cierre. Wav 894 en `audios/continuo-kaggle`, bytes 975,584,980, RIFF 894/894, .part 0, markers 34 (el repush retira el del relanzado), espera-descarga 0, cero wav de 0 bytes al cierre.
- Oleadas: W cerrada salvo gpu en cola (21C+7Q); X en curso (19R+8Q+1C en censo, 21R+7Q al cierre; repush relanza cada COMPLETE tras descarga del vigilante); Y solo gpu QUEUED (3C+1Q). Sin push directo a Kaggle fuera del repush existente bajo lock `kaggle-testing`.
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
- Docs: ESTADO-FO.md + fo1/fo2/fo3 scripts/logs/json + fo-lsremote.txt en este commit, push con recibo ls-remote (hash en el reporte del coordinador).

Relevo FP: próximos COMPLETE entre los 21 X RUNNING / 7 X QUEUED (x-gpu); sin COMPLETE pendientes de descarga al cierre (espera 0), loops vigilante pid2901 / repush pid3267 sin duplicar (si muertos, relanzar setsid únicos). Ojo: si un COMPLETE tiene 18 wav previos sin marker, dejar que el vigilante descargue y verificar sha manifest 12/12 antes de darlo por cerrado. Y solo queda gpu QUEUED.
