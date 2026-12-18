# Coordinador FN VOICEBOX SOLO KAGGLE — cierre 00:36 MST Dec 18

**894 wav (sin netos nuevos: COMPLETE descargados sobre los mismos 18 nombres, anti-duplicado). X 20 RUNNING + 7 QUEUED (x-gpu) + 1 COMPLETE descargado y relanzado (21R+7Q al cierre). Vigilante/repush únicos vivos al cierre.**

- Relevo FM (894 wav, X20R+7Q+1C, docs 6c6ef68): recibo verificado FN, `git ls-remote https://github.com/PabloArboledai/voicebox-apk.git refs/heads/main` = `6c6ef6868f3d07cc42c6106e147bc914b95883eb`, rc=0 (`fn-lsremote.txt`), sin duplicar.
- Loops: vigilante pid27237 (`fc-vigilante.py`) y repush pid27273 (`fc-repush-loop.sh`) únicos vivos durante todo FN, no duplicados ni relanzados. Repush ciclo 07:15 UTC relanzó desintel `voicebox-x-tpu` PUSH v12 (confirmado, pendiente de FM), eduardolicatero `voicebox-x-cpu` PUSH v11 y descargaintelectual7 `voicebox-x-tpu` PUSH v12, `PUSH_DONE 28`; ciclo 07:35 UTC relanzó descargaintelectual `voicebox-x-cpu2` PUSH v13 ya descargado.
- Censo FN1 propio rc=0, 75/75 targets (W28+X28+Y4+kmap7+cuota8), quota_ok 8/8, 125.0 s, SDK solo lectura (`fn1-censo.py/.json/.log`): W 21 COMPLETE + 7 QUEUED (w-gpu); X 20 RUNNING + 7 QUEUED (x-gpu) + 1 COMPLETE; Y fernandocarrerar cpu/cpu2/tpu COMPLETE, gpu QUEUED; kmap 7 ERROR solo lectura intacto, nunca tocado/cancelado. Diff vs FM1: `desintel voicebox-x-tpu COMPLETE -> RUNNING` (relanzado) y `descargaintelectual voicebox-x-cpu2 RUNNING -> COMPLETE`; cuota sin cambio.
- Descarga X COMPLETE: descargaintelectual `voicebox-x-cpu2` completó en FN; el vigilante lo bajó a destino (DL rc=0 07:27 UTC, marker `.descargado`, sin duplicar descarga propia). Verificación FN propia (`fn3-verify.py/.log/.json`): sha256 contra `manifest-x.json` 12/12 OK en descargaintelectual x-cpu2, y también 12/12 en eduardolicatero x-cpu y descargaintelectual7 x-tpu descargados/relanzados en la ventana; RIFF/WAVE en destino. Barrido FN2 (`fn2-download.py/.log/.json`, antes de la descarga del vigilante): 32 candidatos (Y4+X28), 1 COMPLETE sin marker (el x-cpu2 luego descargado), 0 pendientes al cierre. Wav 894 en `audios/continuo-kaggle`, bytes 975,584,980, RIFF 894/894, .part 0, markers 35 antes del relanzamiento (el repush retira el del relanzado), espera-descarga 0, cero wav de 0 bytes al cierre.
- Oleadas: W cerrada salvo gpu en cola (21C+7Q); X en curso (20R+7Q+1C en censo, 21R+7Q tras relanzamiento; repush relanza cada COMPLETE tras descarga del vigilante); Y solo gpu QUEUED (3C+1Q). Sin push directo a Kaggle fuera del repush existente bajo lock `kaggle-testing`.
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
- Docs: ESTADO-FN.md + fn1/fn2/fn3 scripts/logs/json + fn-lsremote.txt en este commit, push con recibo ls-remote (hash en el reporte del coordinador).

Relevo FO: próximos COMPLETE entre los 21 X RUNNING / 7 X QUEUED (x-gpu); sin COMPLETE pendientes de descarga al cierre (espera 0), loops vigilante pid27237 / repush pid27273 sin duplicar (si muertos, relanzar setsid únicos). Ojo: si un COMPLETE tiene 18 wav previos sin marker, dejar que el vigilante descargue y verificar sha manifest 12/12 antes de darlo por cerrado. Y solo queda gpu QUEUED.
