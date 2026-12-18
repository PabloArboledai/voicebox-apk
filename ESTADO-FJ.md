# Coordinador FJ VOICEBOX SOLO KAGGLE — cierre 23:15 MST Dec 17

**894 wav (sin netos nuevos: las descargas COMPLETE sobrescribieron nombres). X 18 RUNNING + 10 QUEUED + 0 COMPLETE al cierre (los 3 COMPLETE ya descargados con sha manifest 12/12 y relanzados). Vigilante/repush únicos vivos al cierre.**

- Relevo FI (894 wav, X19R+9Q, docs 2d2d3f2): recibo verificado FJ, `git ls-remote https://github.com/PabloArboledai/voicebox-apk.git refs/heads/main` = `2d2d3f25136bc6a7eccc7fece0791fdb1bbe3867`, rc=0 (`fj-lsremote.txt`), sin duplicar.
- Loops: vigilante pid27237 (`fc-vigilante.py`) y repush pid27273 (`fc-repush-loop.sh`) únicos vivos durante todo FJ (verificados 06:01, 06:09, 06:13 y 06:15 UTC), no duplicados ni relanzados. Vigilante ciclo nuevo descargó; repush REPUSH 2 06:13:09 UTC con fence 322, PUSH_DONE 28.
- Censo FJ1 propio rc=0, 75/75 targets (W28+X28+Y4+kmap7+cuota8), quota_ok 8/8, 127.1 s, SDK solo lectura (`fj1-censo.py/.json/.log`): W 21 COMPLETE + 7 QUEUED (w-gpu); X 19 RUNNING + 7 QUEUED (x-gpu) + 2 COMPLETE; Y fernandocarrerar cpu/cpu2/tpu COMPLETE, gpu QUEUED; kmap 7 ERROR solo lectura intacto, nunca tocado/cancelado. Diff vs FI1: 5 cambios (`descargaintelectual voicebox-x-cpu RUNNING→COMPLETE`, `felipeoctavi0 voicebox-x-cpu2 COMPLETE→RUNNING`, `felipeoctavi0 voicebox-x-tpu RUNNING→COMPLETE`, `pabloalboreda voicebox-x-cpu COMPLETE→RUNNING`, `pabloalboreda voicebox-x-tpu COMPLETE→RUNNING`), cuota sin cambio.
- Descarga X COMPLETE: el vigilante descargó `descargaintelectual voicebox-x-cpu` COMPLETE rc=0 (304.9 s, 05:56:37 UTC) con marker y sha manifest en destino 12/12 verificado FJ. `felipeoctavi0 voicebox-x-tpu` COMPLETE tenía 18 wav de versión anterior sin marker (FJ2 habría hecho SKIP anti-duplicado), así que FJ3 lo re-descargó dirigido a staging rc=0 (281.0 s, 27 archivos, 18 wav RIFF 18/18, sha manifest 12/12) y movió con marker (`fj3-download-xtpu.py`, `fj3-download.log/.json`); el vigilante lo descargó en paralelo rc=0 (255.7 s) sobre los mismos nombres, sha final 12/12. El vigilante también descargó `pabloalboreda voicebox-x-cpu2` COMPLETE nuevo rc=0 (247.2 s, 06:12:56 UTC), sha manifest destino 12/12. Barrido FJ2 completo rc=0, 32 candidatos (Y4+X28), cero descargas nuevas por FJ2 (`fj2-download.py/.log/.json`): 24 SKIP (marker o 18 wav ya en destino), 8 QUEUED (x-gpu×7 + y-gpu). Wav 894 en `audios/continuo-kaggle`, bytes 975,584,980, RIFF/WAVE 894/894, .part 0, markers 34 y espera-descarga 0 al cierre (el repush 2 relanzó los 3 COMPLETE v12/v12/v12, POST QUEUED, limpiando markers; FJ4 status solo lectura rc=0 confirma los 3 QUEUED: `descargaintelectual voicebox-x-cpu`, `felipeoctavi0 voicebox-x-tpu`, `pabloalboreda voicebox-x-cpu2`).
- Oleadas: W cerrada salvo gpu en cola (21C+7Q); X en curso (18R+10Q: 7 x-gpu + 3 relanzados en cola, 0 COMPLETE pendientes; repush relanza cada COMPLETE tras descarga del vigilante); Y solo gpu QUEUED (3C+1Q). Sin push directo a Kaggle fuera del repush existente bajo lock `kaggle-testing`.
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

- Nota cuota: definición SDK (GPU total 21600s=6h); usada=0 y reserved=0 en 8/8. w/x/y-gpu QUEUED, Kaggle sigue sin ceder GPU; cuota 0 no es ahorro, es cola sin asignar.
- Docs: ESTADO-FJ.md + fj1/fj2/fj3/fj4 scripts/logs/json + fj-lsremote.txt en este commit, push con recibo ls-remote (hash en el reporte del coordinador).

Relevo FK: próximos COMPLETE entre los 18 X RUNNING / 10 X QUEUED; sin COMPLETE pendientes de descarga al cierre (markers 34, espera 0), loops vigilante pid27237 / repush pid27273 sin duplicar (si muertos, relanzar setsid únicos). Ojo: si un COMPLETE tiene 18 wav previos sin marker, FJ2 hace SKIP; descargar dirigido a staging y verificar sha manifest 12/12 antes de marker (caso felipe x-tpu FJ). Y solo queda gpu QUEUED.
