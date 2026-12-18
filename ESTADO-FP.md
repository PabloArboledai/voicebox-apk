# Coordinador FP VOICEBOX SOLO KAGGLE — cierre 01:42 MST Dec 18

**894 wav (sin netos nuevos: 2 X COMPLETE descargados sobre los mismos 18 nombres, anti-duplicado). X 20 RUNNING + 7 QUEUED + 1 COMPLETE en censo, 21R+7Q al cierre tras relanzamientos verificados. Vigilante/repush únicos vivos al cierre, sin duplicar.**

- Relevo FO (894 wav, X21R+7Q, docs c629417): recibo verificado FP, `git ls-remote https://github.com/PabloArboledai/voicebox-apk.git refs/heads/main` = `c6294172b4e1d0331b216da7fa916b97d8893dfa`, rc=0 (`fp-lsremote.txt`), sin duplicar.
- Loops: vigilante pid2901 (`fc-vigilante.py`, CICLO 2 08:22 UTC) y repush pid3267 (`fc-repush-loop.sh`, REPUSH 3 08:36 UTC, `PUSH_DONE 28`), únicos vivos al cierre, no duplicados ni relanzados en FP. Repush relanzó descargaintelectual `voicebox-x-tpu` PUSH v13 y descargaintelectual7 `voicebox-x-cpu2` PUSH v12, ambos ya descargados; verificación puntual FP4: ambos RUNNING, con lo que X queda 21R+7Q (x-gpu) al cierre.
- Censo FP1 propio rc=0, 75/75 targets (W28+X28+Y4+kmap7+cuota8), quota_ok 8/8, 127.5 s, SDK solo lectura (`fp1-censo.py/.json/.log`): W 21 COMPLETE + 7 QUEUED (w-gpu); X 20 RUNNING + 7 QUEUED + 1 COMPLETE; Y fernandocarrerar cpu/cpu2/tpu COMPLETE, gpu QUEUED; kmap 7 ERROR solo lectura intacto, nunca tocado/cancelado. Diff vs FO1: `descargaintelectual voicebox-x-tpu RUNNING -> COMPLETE`, `eduardolicatero voicebox-x-cpu2 COMPLETE -> RUNNING` y `miguelmartinez119 voicebox-x-cpu2 QUEUED -> RUNNING` (relanzados en FO); cuota sin cambio.
- Descarga X COMPLETE: descargaintelectual `voicebox-x-tpu` (COMPLETE en censo FP1; repush REPUSH 2 lo dejó en espera-descarga, vigilante primero) y descargaintelectual7 `voicebox-x-cpu2` (COMPLETE durante la espera, ciclo 2 del vigilante) fueron bajados por el vigilante a destino sin duplicar descarga propia: DL rc=0 08:24 UTC en ambos. Verificación FP propia (`fp3-verify.py/.log/.json`): sha256 contra `manifest-x.json` 12/12 OK en ambos, RIFF/WAVE en destino (markers ya retirados por el repush al relanzar). Barrido FP2 (`fp2-download.py/.log/.json`): 32 candidatos (Y4+X28), 1 COMPLETE sin marker en censo (descargaintelectual x-tpu), 0 pendientes reales al cierre. Wav 894 en `audios/continuo-kaggle`, bytes 975,584,980, RIFF 894/894, .part 0, markers 34 (el repush retira los de los relanzados), espera-descarga 0, cero wav de 0 bytes al cierre.
- Oleadas: W cerrada salvo gpu en cola (21C+7Q); X en curso (20R+7Q+1C en censo, 21R+7Q al cierre; repush relanza cada COMPLETE tras descarga del vigilante); Y solo gpu QUEUED (3C+1Q). Sin push directo a Kaggle fuera del repush existente bajo lock `kaggle-testing`.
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
- Docs: ESTADO-FP.md + fp1/fp2/fp3/fp4 scripts/logs/json + fp-lsremote.txt en este commit, push con recibo ls-remote (hash en el reporte del coordinador).

Relevo FQ: próximos COMPLETE entre los 21 X RUNNING / 7 X QUEUED (x-gpu); sin COMPLETE pendientes de descarga al cierre (espera 0), loops vigilante pid2901 / repush pid3267 sin duplicar (si muertos, relanzar setsid únicos). Ojo: si un COMPLETE tiene 18 wav previos sin marker, dejar que el vigilante descargue y verificar sha manifest 12/12 antes de darlo por cerrado. Y solo queda gpu QUEUED.
