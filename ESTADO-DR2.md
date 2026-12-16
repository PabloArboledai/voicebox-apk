# ESTADO-DR2 — descarga VOICEBOX SOLO KAGGLE

Fecha: 2026-12-16 11:03–11:24 MST (America/Ciudad_Juarez)
Workspace: `~/workspace/voicebox-apk`
Comando ejecutado: `bash dr2-watch.sh` → `DR2_WATCH_RC=0`

## Baseline (DQ, verificado al arranque 11:03 MST)

| Métrica | Valor |
|---|---:|
| wav | 894 |
| bytes wav | 975,584,980 |
| markers `.descargado` | 34 |
| RIFF/WAVE | 894/894 |
| `.part` | 0 |
| espera_descarga | 0 |
| Candidatos por barrido | 32 (Y4 + X28) |

Baseline de la orden: wav894, markers34, X 9R, Y 3C+gpu QUEUED. Coincide con lo medido.

## Loops (únicos, no duplicados, no parados)

| Loop | PID | Estado en los 3 barridos y al cierre |
|---|---:|---|
| vigilante `x-kaggle-vigilante.py` | 40948 | vivo único |
| repush `bash x-repush-loop.sh` | 41648 | vivo único |

Oleadas solo vía el repush existente bajo lock. Cero push directo a Kaggle/GitHub, cero locales, credenciales por ruta (sin valores), kmap intacto, nada en `/tmp`.

## Barridos

| Barrido | Inicio MST | Fin MST | rc | Candidatos | Descargas nuevas | SKIP marker | SKIP 18wav ya en destino | GPU QUEUED | wav / bytes / markers al fin |
|---:|---|---|---:|---:|---:|---:|---:|---:|---|
| 1 | 11:03:32 | 11:06:26 | 0 | 32 | 0 | 3 | 21 | 8 | 894 / 975,584,980 / 34 |
| 2 | 11:13:32 | 11:14:53 | 0 | 32 | 0 | 3 | 21 | 8 | 894 / 975,584,980 / 34 |
| 3 | 11:23:56 | 11:24:41 | 0 | 32 | 0 | 3 | 21 | 8 | 894 / 975,584,980 / 34 |

Detalle por barrido (idéntico en los 3):
- `SKIP_marker_existe_no_duplicar` ×3: `fernandocarrerar voicebox-y-cpu`, `voicebox-y-cpu2`, `voicebox-y-tpu`.
- `SKIP_18wav_ya_en_destino_no_duplicar 18` ×21: X cpu/tpu/cpu2 de las 7 cuentas (desintel, descargaintelectual, felipeoctavi0, eduardolicatero, pabloalboreda, miguelmartinez119, descargaintelectual7).
- `SDK status QUEUED` ×8: 7× `voicebox-x-gpu` + 1× `fernandocarrerar voicebox-y-gpu`. Ningún COMPLETE sin marker, por lo que no hubo descarga (guarda anti-duplicado estricta cumplida).
- Duplicados evitados: 24 por barrido, 72 chequeos en total. Descargas: 0. COMPLETE/MOVIDO nuevos: 0.

## Conteo final (verificado 11:25 MST, tras el barrido 3)

| Métrica | Final | Δ vs baseline |
|---|---:|---:|
| wav | 894 | 0 |
| bytes wav | 975,584,980 | 0 |
| markers `.descargado` | 34 | 0 |
| `.part` | 0 | 0 |

🟠 Sin avance de descarga en DR2: todo lo COMPLETE ya estaba descargado (marker/18wav) y los 8 GPU siguen QUEUED en Kaggle. Medida: el vigilante (40948) y el repush (41648) quedan vivos únicos; cuando un GPU pase a COMPLETE sin marker, el siguiente barrido lo descarga sin duplicar.

## Evidencia

- `dr2-watch.log` (9603 bytes): inicio/fin y rc de los 3 barridos.
- `dr2-watch-stdout.log`: salida completa, `DR2_WATCH_RC=0`.
- `dr2-download-1.log` / `dr2-download-2.log` / `dr2-download-3.log` + `dr2-download-1.json` / `dr2-download-2.json` / `dr2-download-3.json`: ANTES/DESPUES y SKIP/QUEUED por candidato.
