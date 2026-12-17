# EM2 descarga VOICEBOX SOLO KAGGLE — cierre 10:52 MST Dec 17

- Loops vivos únicos verificados sin duplicar ni parar: vigilante pid7133 (`x-kaggle-vigilante.py`, CICLO 2 10:41 MST), repush pid7180 (`bash x-repush-loop.sh`). Oleadas solo vía repush bajo lock: REPUSH 3 10:32 MST PUSH_DONE 28 (REPUSH 1/2/3 en `el-repush.log`, log heredado del relanzamiento EL).
- Adaptación el2→em2 (`em2-download.py`/`em2-watch.sh`), py_compile/bash -n OK, 3 barridos Y4+X28 rc=0 (10:39/10:48/10:50 MST), cero descargas/duplicados (SKIP anti-duplicado marker/18wav, 8 gpu QUEUED). Único X COMPLETE (eduardolicatero x-tpu) ya con 18 wav previos → SKIP, sin re-descargar.
- Markers 34 estables durante los barridos (EL cerró 37, espera3; al relevo EM markers34, espera1, sin wav nuevos). Cierre lectura propia 10:52 MST: wav894, bytes975,584,980, RIFF894/894, markers34, .part0, espera1, cero wav 0B.
- Cero cómputo en locales de Rubén, solo Kaggle, kmap solo lectura intacto, credenciales solo por ruta nunca valores, nada en /tmp.
