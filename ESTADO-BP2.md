# ESTADO-BP2 VOICEBOX SOLO KAGGLE — descarga COMPLETE X (2026-12-14 20:59–21:35 MST)

- Alcance: 3 barridos X28 espaciados, descarga solo COMPLETE sin marker/wav previos a `audios/continuo-kaggle/`, staging `bp2-staging/`, RIFF doble lectura anti-duplicado. Oleadas solo vía repush pid2533 existente bajo lock si hueco real; cero push directo BP2. Cero cómputo locales Rubén, solo Kaggle, cero audios no-Kaggle, kmap intacto solo lectura, credenciales ruta `~/.kaggle/testing-accounts.json` nunca valores, nada parado, no duplicar vigilante/repush.
- Adaptación: `bo2-download.py`/`bo2-watch.sh` → `bp2-download.py`/`bp2-watch.sh`, renombres sin residuos `bo2` (grep limpio), baseline en cabecera BO cierre 20:47 MST, watch a exactamente 3 barridos (inicios aprox. 0/14/28 min; reales 0/16/29 por duración barrido). `py_compile` OK, `bash -n` OK.
- Baseline BO cierre 20:47 MST verificado 20:59 MST: wav840, bytes912,947,296, RIFF840/840, markers31, .part0, .espera-descarga3, X18R+7Q+3C.

## Barridos (rc=0 los 3, cero descargas)
- Barrido 1 20:59:58–21:16:09 MST rc=0: X17R+7Q+4C. COMPLETE: descargaintelectual/voicebox-x-cpu (nuevo vs BO), descargaintelectual7/voicebox-x-cpu, pabloalboreda/voicebox-x-cpu, desintel/voicebox-x-tpu; los 4 con 18 wav ya en destino sin marker → `SKIP_restauracion_vigilante_wav_ya_en_destino_no_duplicar`, cero DL. ANTES wav840 bytes912,947,296 RIFF840/840 markers31 .part0 espera3 → DESPUÉS wav840 bytes912,947,296 RIFF840/840 markers31 .part0 espera4.
- Barrido 2 21:16:09–21:29:28 MST rc=0: X17R+7Q+4C. Mismos 4 COMPLETE con wav previo → SKIP anti-duplicado, cero DL. ANTES wav840 bytes912,947,296 RIFF840/840 markers31 .part0 espera4 → DESPUÉS wav840 bytes912,947,296 RIFF840/840 markers31 .part0 espera4.
- Barrido 3 21:29:28–21:34:45 MST rc=0: X16R+7Q+5C. COMPLETE: los 4 anteriores + felipeoctavi0/voicebox-x-cpu2 (nuevo en este barrido); los 5 con 18 wav ya en destino sin marker → SKIP anti-duplicado, cero DL. ANTES wav840 bytes912,947,296 RIFF840/840 markers31 .part0 espera4 → DESPUÉS wav840 bytes912,947,296 RIFF840/840 markers31 .part0 espera5.
- Ventana barridos 34m48s; verificación de cierre hasta 21:35:14 MST (ventana total 35m16s). `bp2-staging/` no se creó: ningún COMPLETE era elegible sin wav previo.

## Cierre verificado 21:35 MST
- Doble lectura independiente idéntica (21:35:08 y 21:35:14 MST): wav840, bytes912,947,296, RIFF840/840, markers31, .part0, espera5, cero wav 0B.
- `.espera-descarga` (5): descargaintelectual-voicebox-x-cpu, descargaintelectual7-voicebox-x-cpu, desintel-voicebox-x-tpu, felipeoctavi0-voicebox-x-cpu2, pabloalboreda-voicebox-x-cpu (18 wav c/u ya en destino, sin marker).
- Loops únicos vivos todo el ciclo y al cierre: vigilante pid2528, repush pid2533. No se duplicaron, nada se paró.
- Oleada: hueco potencial de 5 COMPLETE (X16R+7Q+5C) dejado al repush pid2533 existente bajo lock; cero push directo BP2. Al cierre 21:35 MST seguían espera5/markers31, sin push BP2 verificado.

## Novedad real
- 🟡 SÍ en estado Kaggle vs BO (X18R+7Q+3C → X16R+7Q+5C, espera3→5; nuevos COMPLETE descargaintelectual/voicebox-x-cpu y felipeoctavi0/voicebox-x-cpu2); NO en audios: wav/bytes/RIFF/markers/.part idénticos a baseline, cero descargas nuevas por anti-duplicado (wav previos en los 5 COMPLETE).
- Evidencia: `bp2-watch.log`, `bp2-download-{1,2,3}.log`/`.json`, `bp2-download.py`, `bp2-watch.sh`.
