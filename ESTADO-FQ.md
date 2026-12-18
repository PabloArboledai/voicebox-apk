# Coordinador FQ VOICEBOX SOLO KAGGLE — cierre 02:04 MST Dec 18

**894 wav (sin netos nuevos: 2 X COMPLETE descargados sobre los mismos 18 nombres, anti-duplicado). X 19 RUNNING + 8 QUEUED + 1 COMPLETE en censo, 20R+7Q+1C al cierre (miguelmartinez119 x-tpu ya RUNNING; desintel x-cpu COMPLETE ya descargado, repush lo relanza en su próximo ciclo). Vigilante/repush únicos vivos al cierre, sin duplicar.**

- Relevo FP (894 wav, X21R+7Q, docs 5206d7b): recibo verificado FQ, `git ls-remote https://github.com/PabloArboledai/voicebox-apk.git refs/heads/main` = `5206d7bffd4af430330401cc16a55f50cdfb5e6e`, rc=0 (`fq-lsremote.txt`), sin duplicar.
- Loops: vigilante pid2901 (`fc-vigilante.py`, CICLO 5 08:58 UTC) y repush pid3267 (`fc-repush-loop.sh`, REPUSH 4 08:57 UTC, `PUSH_DONE 28`), únicos vivos al cierre, no duplicados ni relanzados en FQ. Repush relanzó miguelmartinez119 `voicebox-x-tpu` PUSH v12 tras su descarga; verificación puntual FQ4: miguelmartinez119 x-tpu RUNNING, desintel x-cpu COMPLETE (descargado, pendiente de relanzamiento del repush), con lo que X queda 20R+7Q+1C al cierre.
- Censo FQ1 propio rc=0, 75/75 targets (W28+X28+Y4+kmap7+cuota8), quota_ok 8/8, 149.4 s, SDK solo lectura (`fq1-censo.py/.json/.log`): W 21 COMPLETE + 7 QUEUED (w-gpu); X 19 RUNNING + 8 QUEUED + 1 COMPLETE; Y fernandocarrerar cpu/cpu2/tpu COMPLETE, gpu QUEUED; kmap 7 ERROR solo lectura intacto, nunca tocado/cancelado. Diff vs FP1: `desintel voicebox-x-cpu RUNNING -> COMPLETE`, `descargaintelectual voicebox-x-tpu COMPLETE -> RUNNING` y `miguelmartinez119 voicebox-x-tpu RUNNING -> QUEUED` (relanzado en REPUSH 4, RUNNING ya en FQ4); cuota sin cambio.
- Descarga X COMPLETE: miguelmartinez119 `voicebox-x-tpu` (DL rc=0 08:48 UTC vigilante ciclo 4, relanzado por repush) y desintel `voicebox-x-cpu` (COMPLETE en censo FQ1 con espera-descarga, DL rc=0 09:01 UTC vigilante ciclo 5) fueron bajados por el vigilante a destino sin duplicar descarga propia. Verificación FQ propia (`fq3-verify.py/.log/.json`): sha256 contra `manifest-x.json` 12/12 OK en ambos, RIFF/WAVE en destino. Barrido FQ2 (`fq2-download.py/.log/.json`): 32 candidatos (Y4+X28), 0 COMPLETE sin marker, 0 pendientes reales de descarga al cierre. Wav 894 en `audios/continuo-kaggle`, bytes 975,584,980, RIFF 894/894, .part 0, markers 35, espera-descarga 1 (desintel-voicebox-x-cpu, la retira el repush al relanzar), cero wav de 0 bytes al cierre.
- Oleadas: W cerrada salvo gpu en cola (21C+7Q); X en curso (19R+8Q+1C en censo, 20R+7Q+1C al cierre; repush relanza cada COMPLETE tras descarga del vigilante); Y solo gpu QUEUED (3C+1Q). Sin push directo a Kaggle fuera del repush existente bajo lock `kaggle-testing`.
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
- Docs: ESTADO-FQ.md + fq1/fq2/fq3/fq4 scripts/logs/json + fq-lsremote.txt en este commit, push con recibo ls-remote (hash en el reporte del coordinador).

Relevo FR: repush debe relanzar desintel `voicebox-x-cpu` (COMPLETE descargado, espera-descarga presente) en su próximo ciclo; próximos COMPLETE entre los 20 X RUNNING / 7 X QUEUED (x-gpu); sin COMPLETE pendientes de descarga al cierre, loops vigilante pid2901 / repush pid3267 sin duplicar (si muertos, relanzar setsid únicos). Ojo: si un COMPLETE tiene 18 wav previos sin marker, dejar que el vigilante descargue y verificar sha manifest 12/12 antes de darlo por cerrado. Y solo queda gpu QUEUED.
