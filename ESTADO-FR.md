# Coordinador FR VOICEBOX SOLO KAGGLE — cierre 02:26 MST Dec 18

**894 wav (sin netos nuevos: 2 X COMPLETE descargados sobre los mismos 18 nombres, anti-duplicado). X 18 RUNNING + 9 QUEUED + 1 COMPLETE en censo, 20R+7Q+1C al cierre (desintel y descargaintelectual7 x-cpu ya RUNNING tras repush; miguelmartinez119 x-cpu COMPLETE ya descargado, repush lo relanza en su próximo ciclo). Vigilante/repush únicos vivos al cierre, sin duplicar.**

- Relevo FQ (894 wav, X20R+7Q+1C, docs 1f6fe3e): recibo verificado FR, `git ls-remote https://github.com/PabloArboledai/voicebox-apk.git refs/heads/main` = `1f6fe3e05d25bc164a5ceaf84122b9ad4a9f36ca`, rc=0 (`fr-lsremote.txt`), sin duplicar.
- Loops: vigilante pid2901 (`fc-vigilante.py`, CICLO 7 09:23 UTC) y repush pid3267 (`fc-repush-loop.sh`, REPUSH 5 09:17 UTC, `PUSH_DONE 28`), únicos vivos al cierre, no duplicados ni relanzados en FR. Repush relanzó en REPUSH 5 descargaintelectual7 `voicebox-x-cpu` PUSH v12 y desintel `voicebox-x-cpu` PUSH v13 tras sus descargas; verificación puntual FR4: ambos x-cpu RUNNING, miguelmartinez119 x-cpu COMPLETE (descargado, pendiente de relanzamiento del repush), con lo que X queda 20R+7Q+1C al cierre.
- Censo FR1 propio rc=0, 75/75 targets (W28+X28+Y4+kmap7+cuota8), quota_ok 8/8, 127.1 s, SDK solo lectura (`fr1-censo.py/.json/.log`): W 21 COMPLETE + 7 QUEUED (w-gpu); X 18 RUNNING + 9 QUEUED + 1 COMPLETE; Y fernandocarrerar cpu/cpu2/tpu COMPLETE, gpu QUEUED; kmap 7 ERROR solo lectura intacto, nunca tocado/cancelado. Diff vs FQ1: `desintel voicebox-x-cpu COMPLETE -> QUEUED`, `miguelmartinez119 voicebox-x-cpu RUNNING -> COMPLETE`, `miguelmartinez119 voicebox-x-tpu QUEUED -> RUNNING` y `descargaintelectual7 voicebox-x-cpu RUNNING -> QUEUED` (los dos x-cpu en cola pasaron a RUNNING ya en FR4); cuota sin cambio.
- Descarga X COMPLETE: descargaintelectual7 `voicebox-x-cpu` (DL rc=0 09:13 UTC vigilante ciclo 6, relanzado por repush) y miguelmartinez119 `voicebox-x-cpu` (COMPLETE en censo FR1 sin marker con 18 wav previos, DL rc=0 09:25 UTC vigilante ciclo 7) fueron bajados por el vigilante a destino sin duplicar descarga propia. Verificación FR propia (`fr3-verify.py/.log/.json`): sha256 contra `manifest-x.json` 12/12 OK en ambos, RIFF/WAVE en destino. Barrido FR2 (`fr2-download.py/.log/.json`, re-corrido tras la descarga): 32 candidatos (Y4+X28), 0 COMPLETE sin marker, 0 pendientes reales de descarga al cierre. Wav 894 en `audios/continuo-kaggle`, bytes 975,584,980, RIFF 894/894, .part 0, markers 35, espera-descarga 0, cero wav de 0 bytes al cierre.
- Oleadas: W cerrada salvo gpu en cola (21C+7Q); X en curso (18R+9Q+1C en censo, 20R+7Q+1C al cierre; repush relanza cada COMPLETE tras descarga del vigilante); Y solo gpu QUEUED (3C+1Q). Sin push directo a Kaggle fuera del repush existente bajo lock `kaggle-testing`.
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
- Docs: ESTADO-FR.md + fr1/fr2/fr3/fr4 scripts/logs/json + fr-lsremote.txt en este commit, push con recibo ls-remote (hash en el reporte del coordinador).

Relevo FS: repush debe relanzar miguelmartinez119 `voicebox-x-cpu` (COMPLETE descargado, marker presente) en su próximo ciclo (~09:37 UTC); próximos COMPLETE entre los 20 X RUNNING / 7 X QUEUED (x-gpu); sin COMPLETE pendientes de descarga al cierre, loops vigilante pid2901 / repush pid3267 sin duplicar (si muertos, relanzar setsid únicos). Ojo: si un COMPLETE tiene 18 wav previos sin marker, dejar que el vigilante descargue y verificar sha manifest 12/12 antes de darlo por cerrado. Y solo queda gpu QUEUED.
