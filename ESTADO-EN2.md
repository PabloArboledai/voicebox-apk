# EN2 descarga VOICEBOX SOLO KAGGLE — cierre 11:40 MST Dec 17

- Loops al relevo EN: vigilante pid7133 y repush pid7180 MUERTOS (último log vigilante 11:00 MST / repush REPUSH 4 PUSH_DONE 28 10:54 MST en `el-repush.log`); relanzados únicos 11:11 MST sin duplicar: vigilante pid12205 (`x-kaggle-vigilante.py`), repush pid12207 (`bash x-repush-loop.sh`, log nuevo `en-repush.log`: REPUSH 1 11:11 MST PUSH_DONE 28, REPUSH 2 11:34 MST en curso al cierre). Oleadas solo vía repush bajo lock.
- Adaptación em2→en2 (`en2-download.py`/`en2-watch.sh`), py_compile/bash -n OK, 3 barridos Y4+X28 rc=0 (11:24/11:30/11:35 MST), cero descargas/duplicados (SKIP anti-duplicado marker/18wav, 8 gpu QUEUED, X sin COMPLETE: 14R+14Q).
- Markers 34 estables durante los barridos (al relevo 35/espera1; oleada repush 11:11 retiró marker+espera de eduardolicatero x-tpu al re-empujarlo, sus 18 wav intactos → SKIP). Cierre lectura propia 11:40 MST: wav894, bytes975,584,980, RIFF894/894, markers34, .part0, espera0, cero wav 0B.
- Cero cómputo en locales de Rubén, solo Kaggle, kmap solo lectura intacto, credenciales solo por ruta nunca valores, nada en /tmp.
