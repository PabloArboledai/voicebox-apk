# CX2 descarga VOICEBOX SOLO KAGGLE — cierre 21:02 MST Dec 15

- Hijo CX2 errored por restart de daemon ~20:58 MST tras 2 barridos; coordinador ejecutó directo barrido 3 (timeout egress 170s, parcial: Y cpu/cpu2 RUNNING, y-gpu QUEUED confirmados).
- Barridos 1-2 rc=0: cero descargas/duplicados, 42 SKIP anti-duplicado (COMPLETE con 18 wav previos/marker), Y sin COMPLETE.
- Loops muertos por restart; relanzados únicos vigilante pid316934 / repush pid316935 vivos al cierre, sin duplicar. Oleadas solo vía repush bajo lock, cero push directo.
- Verificado: wav840, bytes912,947,296, RIFF840/840, markers31, .part0, espera2.
- Cero cómputo locales Rubén, solo Kaggle, cero audios no-Kaggle, credenciales por ruta.
