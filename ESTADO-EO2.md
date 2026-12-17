# EO2 descarga VOICEBOX SOLO KAGGLE — cierre 12:40 MST Dec 17

- Loops al relevo EO: vigilante pid12205 y repush pid12207 VIVOS únicos (verificado 12:07/12:20/12:40 MST, sin duplicar ni relanzar; repush REPUSH 3 12:01 MST y REPUSH 4 12:23 MST en `en-repush.log`, ambos PUSH_DONE 28 con 28 SKIP queued/running, cero push nuevo). Oleadas solo vía repush bajo lock.
- Adaptación en2→eo2 (`eo2-download.py`/`eo2-watch.sh`), py_compile/bash -n OK, 3 barridos Y4+X28 rc=0 (12:28/12:33/12:39 MST), cero descargas/duplicados (SKIP anti-duplicado marker/18wav, 8 gpu QUEUED, X sin COMPLETE: 16R+12Q).
- Markers 34 estables durante los barridos. Cierre lectura propia 12:40 MST: wav894, bytes975,584,980, RIFF894/894, markers34, .part0, espera0, cero wav 0B.
- Cero cómputo en locales de Rubén, solo Kaggle, kmap solo lectura intacto, credenciales solo por ruta nunca valores, nada en /tmp.
