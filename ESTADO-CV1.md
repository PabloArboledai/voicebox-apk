# CV1 censo VOICEBOX SOLO KAGGLE — 19:41–19:47 MST Dec 15
- Script `cv1-censo.py` adaptado de `cu1-censo.py` (sed cu→cv donde aplica; diff revisado: salida `cv1-censo.json`, `CV1_RESUME`, baseline CU y diff vs `cu1-censo.json`). Solo lectura, 75 targets: W28 + X28 + Y4 fernandocarrerar + kmap7 solo lectura + cuota 8 cuentas. Datos: `cv1-censo.json`, log `cv1-censo.log`.
- Ejecución: intento1 sin `kagglesdk` en python del sistema (log guardado); corrida con `~/.venv-kaggle/bin/python` cortada por timeout del tool en 69/75 (intento2 guardado); resume `CV1_RESUME=1` de los 6 faltantes rc=0, restantes_exc 0. W/X/kmap/cuota testing medidos 19:41–19:46 MST; Y4 + cuota fernandocarrerar + kmap descargaintelectual7 en el resume 19:47 MST.
- wav840 (diff vs CU1: 0). Cero cómputo locales Rubén, solo Kaggle, cero audios no-Kaggle, kmap intacto solo lectura nunca tocado/cancelado, credenciales por ruta nunca valores, nada en /tmp.

## Estados
- W 21 COMPLETE + 7 QUEUED: en las 7 cuentas w-cpu/w-cpu2/w-tpu COMPLETE, w-gpu QUEUED.
- X 19 RUNNING + 9 QUEUED + 0 COMPLETE: x-cpu2 RUNNING 7/7; x-cpu RUNNING 6/7 (pabloalboreda QUEUED); x-tpu RUNNING 6/7 (desintel QUEUED); x-gpu QUEUED 7/7.
- Y fernandocarrerar: y-cpu RUNNING, y-cpu2 RUNNING, y-gpu QUEUED, y-tpu RUNNING.
- kmap-gateway-qwen2-5-0-5b: 7 ERROR, solo lectura, intacto.

| Cuenta | W (cpu/cpu2/gpu/tpu) | X (cpu/cpu2/gpu/tpu) | kmap |
|---|---|---|---|
| desintel | C/C/Q/C | R/R/Q/Q | ERROR |
| descargaintelectual | C/C/Q/C | R/R/Q/R | ERROR |
| felipeoctavi0 | C/C/Q/C | R/R/Q/R | ERROR |
| eduardolicatero | C/C/Q/C | R/R/Q/R | ERROR |
| miguelmartinez119 | C/C/Q/C | R/R/Q/R | ERROR |
| pabloalboreda | C/C/Q/C | Q/R/Q/R | ERROR |
| descargaintelectual7 | C/C/Q/C | R/R/Q/R | ERROR |
| fernandocarrerar | Y: R/R/Q/R | — | — |

## Cuota GPU/TPU quemada (8 cuentas)
Refresh 2026-12-19T00:00:00Z en 8/8. Diff de cuota vs CU1: ninguno.

| Cuenta | GPU usada/total | GPU reserved | TPU usada/total | TPU reserved |
|---|---|---|---|---|
| fernandocarrerar | 0s/21600s | 0s | 0s/72000s | 0s |
| desintel | 0s/21600s | 0s | 0s/72000s | 0s |
| descargaintelectual | 0s/21600s | 0s | 0s/72000s | 0s |
| felipeoctavi0 | 0s/21600s | 0s | 0s/72000s | 0s |
| eduardolicatero | 0s/21600s | 0s | 0s/72000s | 0s |
| miguelmartinez119 | 0s/21600s | 0s | 0s/72000s | 0s |
| pabloalboreda | 0s/21600s | 0s | 0s/72000s | 0s |
| descargaintelectual7 | 0s/21600s | 0s | 0s/72000s | 0s |

## Diff vs CU1 (19:11–19:15 MST) y novedad real
- 7 cambios, todos QUEUED→RUNNING: `voicebox-x-cpu2` en desintel, descargaintelectual, felipeoctavi0, eduardolicatero, miguelmartinez119, pabloalboreda y descargaintelectual7. X pasa de 12R+16Q a 19R+9Q.
- Sin cambio: W 21C+7Q, Y cpu/cpu2/tpu RUNNING + gpu QUEUED, kmap 7ERROR, cuota quemada 0s GPU/TPU reserved 0 en 8/8, wav840.
- Novedad real: SÍ en Kaggle (oleada x-cpu2 arrancó en las 7 cuentas testing); NO audios nuevos (wav840, diff 0) y ningún COMPLETE nuevo en X/Y para descargar.
