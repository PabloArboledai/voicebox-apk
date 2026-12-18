# Coordinador FK VOICEBOX SOLO KAGGLE — cierre 23:30 MST Dec 17

**894 wav (sin netos nuevos: cero X COMPLETE en FK). X 21 RUNNING + 7 QUEUED (x-gpu) + 0 COMPLETE. Vigilante/repush únicos vivos al cierre.**

- Relevo FJ (894 wav, X18R+10Q, docs 1759b4b): recibo verificado FK, `git ls-remote https://github.com/PabloArboledai/voicebox-apk.git refs/heads/main` = `1759b4ba0b9463cd31c8a585f61e38a1855ea6dc`, rc=0 (`fk-lsremote.txt`), sin duplicar.
- Loops: vigilante pid27237 (`fc-vigilante.py`) y repush pid27273 (`fc-repush-loop.sh`) únicos vivos durante todo FK (verificados 06:21, 06:25 y 06:30 UTC), no duplicados ni relanzados. Vigilante cerró ciclo 06:26:23 UTC sin descargas nuevas; repush último `PUSH_DONE 28` (06:13 UTC, de FJ).
- Censo FK1 propio rc=0, 75/75 targets (W28+X28+Y4+kmap7+cuota8), quota_ok 8/8, 121.8 s, SDK solo lectura (`fk1-censo.py/.json/.log`): W 21 COMPLETE + 7 QUEUED (w-gpu); X 21 RUNNING + 7 QUEUED (x-gpu) + 0 COMPLETE; Y fernandocarrerar cpu/cpu2/tpu COMPLETE, gpu QUEUED; kmap 7 ERROR solo lectura intacto, nunca tocado/cancelado. Vs cierre FJ (X18R+10Q): los 3 relanzados por repush en FJ (`descargaintelectual voicebox-x-cpu`, `felipeoctavi0 voicebox-x-tpu`, `pabloalboreda voicebox-x-cpu2`) pasaron QUEUED→RUNNING; cuota sin cambio.
- Descarga X COMPLETE: cero candidatos COMPLETE en FK (X 0 COMPLETE en censo y en barrido). Barrido FK2 completo rc=0, 32 candidatos (Y4+X28), cero descargas (`fk2-download.py/.log/.json`): 24 SKIP (3 marker Y + 21×18 wav ya en destino) y 8 QUEUED (x-gpu×7 + y-gpu, status SDK confirmado). Sin descarga no hay sha nuevo que verificar; sha manifest 12/12 de FJ sigue vigente en destino. Wav 894 en `audios/continuo-kaggle`, bytes 975,584,980, RIFF/WAVE 894/894, .part 0, markers 34, espera-descarga 0.
- Oleadas: W cerrada salvo gpu en cola (21C+7Q); X en curso (21R+7Q, 0 COMPLETE pendientes; repush relanza cada COMPLETE tras descarga del vigilante); Y solo gpu QUEUED (3C+1Q). Sin push directo a Kaggle fuera del repush existente bajo lock `kaggle-testing`.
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
- Docs: ESTADO-FK.md + fk1/fk2 scripts/logs/json + fk-lsremote.txt en este commit, push con recibo ls-remote (hash en el reporte del coordinador).

Relevo FL: próximos COMPLETE entre los 21 X RUNNING / 7 X QUEUED (x-gpu); sin COMPLETE pendientes de descarga al cierre (markers 34, espera 0), loops vigilante pid27237 / repush pid27273 sin duplicar (si muertos, relanzar setsid únicos). Ojo: si un COMPLETE tiene 18 wav previos sin marker, FK2 hace SKIP; descargar dirigido a staging y verificar sha manifest 12/12 antes de marker (caso felipe x-tpu FJ). Y solo queda gpu QUEUED.
