# EL2 descarga VOICEBOX SOLO KAGGLE — cierre 10:03 MST Dec 17

- Loops muertos al relevo (última actividad vigilante/repush ~07:15 MST); relanzados únicos 09:43 MST sin duplicar: vigilante pid7133 (`x-kaggle-vigilante.py`), repush pid7180 (`bash x-repush-loop.sh`), vivos únicos al cierre. Oleada repush bajo lock: REPUSH 1 PUSH_DONE 28, 1 push (miguelmartinez119 x-tpu COMPLETE sin marker >2h), resto SKIP queued/running/complete-sin-descargar.
- Adaptación ek2→el2 (`el2-download.py`/`el2-watch.sh`), py_compile/bash -n OK, 3 barridos Y4+X28 rc=0 (09:51/09:56/10:02 MST), cero descargas/duplicados (SKIP anti-duplicado marker/18wav, 8 gpu QUEUED). X COMPLETE (desintel/felipeoctavi0/descargaintelectual7 x-cpu, eduardolicatero x-tpu) ya con 18 wav/marker previos → SKIP, sin re-descargar.
- Markers 34→37 durante los barridos (vigilante restaurando markers, sin wav nuevos). Cierre lectura propia 10:04 MST: wav894, bytes975,584,980, RIFF894/894, markers37, .part0, espera3, cero wav 0B.
- Cero cómputo en locales de Rubén, solo Kaggle, kmap solo lectura intacto, credenciales solo por ruta nunca valores, nada en /tmp.
