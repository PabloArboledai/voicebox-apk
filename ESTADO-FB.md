# Coordinador FB VOICEBOX SOLO KAGGLE — cierre 20:52 MST Dec 17

**Sin audios nuevos netos: 894 wav. X 21 RUNNING + 0 COMPLETE + 7 QUEUED (x-gpu). Loops vivos únicos, sin duplicar ni parar.**

- Relevo EZ (894 wav, X21R+7Q, docs 2624f60) vía FA: FA quedó pausado por un aviso de riesgo; por la autorización permanente de Rubén (ejecuta todo) FB retoma sin esperar y sin rehacer lo hecho. No constan archivos fa* ni ESTADO-FA.md en el workspace: FA no dejó censo/descarga propios, este ESTADO-FB lo incluye y lo cierra. Recibo EZ verificado FB: `git ls-remote origin main` = `2624f6004e8780f91ffd5563e9c95b2a234fdfef` == HEAD local, rc=0 (`fb-lsremote.txt`, 20:41 MST).
- Loops vivos únicos todo el relevo: vigilante pid47649 / repush pid56700 (elapsed ~1:41/1:36 h a las 20:52 MST), sin duplicar ni parar. Durante la pausa FA siguieron trabajando: REPUSH 4 (20:18 MST) vio felipeoctavi0 voicebox-x-cpu COMPLETE sin descargar y lo dejó al vigilante (sus 18 wav quedaron en destino 20:18 MST, mismos nombres, conteo neto sin cambio); REPUSH 5 (20:39 MST) PUSH_DONE 28 relanzó ese kernel (v10, POST ok), resto queued/running. Con eso X volvió a 21R+7Q y markers se quedaron en 34.
- Censo FB1 propio rc=0, 75/75 targets (W28+X28+Y4+kmap7+cuota8), quota_ok 8/8, 139.6 s, SDK solo lectura (`fb1-censo.py/.json/.log`): W 21 COMPLETE + 7 QUEUED (w-gpu); X 21 RUNNING + 7 QUEUED (x-gpu), 0 COMPLETE; Y fernandocarrerar cpu/cpu2/tpu COMPLETE, gpu QUEUED; kmap 7 ERROR solo lectura intacto, nunca tocado/cancelado. Diff vs EZ1: 0 cambios, cuota sin cambio, wav_diff 0, espera-descarga 0.
- Descarga X COMPLETE: barrido FB2 completo rc=0, 32 candidatos (Y4+X28), cero descargas nuevas/duplicados (`fb2-download.py/.log/.json`): 24 SKIP (3 marker Y + 21 con 18 wav ya en destino), 8 QUEUED (x-gpu×7 + y-gpu, status SDK 12.0–15.9 s c/u). Nota honesta: el primer intento FB2 traía un bug de renombrado (miguelmartinez119 quedó mal escrito en la copia del script y sus 4 status fallaron); se corrigió el nombre y se repitió el barrido completo, que es el log/json que queda. Wav 894 en `audios/continuo-kaggle`, bytes 975,584,980, RIFF/WAVE 894/894, markers 34, .part 0, espera-descarga 0.
- Oleadas: W cerrada salvo gpu en cola (21C+7Q); X en curso (21R+7Q gpu, repush relanza cada COMPLETE tras descarga del vigilante); Y solo gpu QUEUED (3C+1Q). Sin push directo a Kaggle fuera del repush existente bajo lock.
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
- Docs: ESTADO-FB.md + fb1/fb2 scripts/logs/json + fb-lsremote.txt en este commit, push con recibo ls-remote (hash en el reporte del coordinador).

Relevo FC: próximos COMPLETE entre los 21 X RUNNING / 7 X QUEUED (gpu); loops vigilante pid47649 / repush pid56700 sin duplicar (si muertos, relanzar setsid únicos). Y solo queda gpu QUEUED. Ojo al copiar scripts por renombrado: no sustituir subcadenas dentro de nombres de cuenta (bug FB2 corregido).
