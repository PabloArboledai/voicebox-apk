# ESTADO-DN1 — Censo VOICEBOX SOLO KAGGLE

- Fecha censo: 2026-12-16 04:54:50 MST (11:54:50 UTC inicio, duración 562.9 s)
- Baseline DM: wav894, W21C+7Q, X1R+26Q+1C, Y fernandocarrerar 3C+gpu QUEUED, kmap 7ERROR solo lectura, cuota GPU/TPU quemada 0s/0s en 8 cuentas (fernandocarrerar, desintel, descargaintelectual, felipeoctavi0, eduardolicatero, miguelmartinez119, pabloalboreda, descargaintelectual7), refresh 2026-12-19, commit 825374c sin recibo, vigilante pid1900/repush pid2163 vivos no duplicar.
- Ejecución: `cd ~/workspace/voicebox-apk && ~/.venv-kaggle/bin/python dn1-censo.py > dn1-censo.log 2>&1` → **rc=0**
- Evidencia: `py_compile=OK`, `RONDA 1 targets=75`, `RONDA 2 targets=0 elapsed=562.9s`, `restantes_exc 0`, `CENSO_DN1_DONE 562.9 s`
- Solo lectura Kaggle; cero cómputo en locales de Rubén; cero audios no-Kaggle; kmap intacto solo lectura, nunca tocado/cancelado; credenciales solo por ruta, nunca valores; nada en /tmp; no push directo a Kaggle; sin push GitHub en DN1.
- Vigilante pid 1900 (`x-kaggle-vigilante.py`) y repush pid 2163 (`x-repush-loop.sh`) verificados vivos tras el censo, no duplicados ni parados.

## Cuota GPU/TPU — 8 cuentas

Saldo = total − quemada (used) − reservada (reserved). Refresh: 2026-12-19T00:00:00.000Z en las 8.

| Cuenta | GPU quemada | GPU reservada | GPU saldo / total | TPU quemada | TPU reservada | TPU saldo / total |
|---|---:|---:|---:|---:|---:|---:|
| desintel | 0s | 0s | 21600s / 21600s (6 h) | 0s | 0s | 72000s / 72000s (20 h) |
| descargaintelectual | 0s | 0s | 21600s / 21600s (6 h) | 0s | 0s | 72000s / 72000s (20 h) |
| felipeoctavi0 | 0s | 0s | 21600s / 21600s (6 h) | 0s | 0s | 72000s / 72000s (20 h) |
| eduardolicatero | 0s | 0s | 21600s / 21600s (6 h) | 0s | 0s | 72000s / 72000s (20 h) |
| miguelmartinez119 | 0s | 0s | 21600s / 21600s (6 h) | 0s | 0s | 72000s / 72000s (20 h) |
| pabloalboreda | 0s | 0s | 21600s / 21600s (6 h) | 0s | 0s | 72000s / 72000s (20 h) |
| descargaintelectual7 | 0s | 0s | 21600s / 21600s (6 h) | 0s | 0s | 72000s / 72000s (20 h) |
| fernandocarrerar | 0s | 0s | 21600s / 21600s (6 h) | 0s | 0s | 72000s / 72000s (20 h) |

Cuota OK: **8/8**. Total agregado intacto: GPU 172800s (48 h), TPU 576000s (160 h), quemada 0s/0s.

## W / X / Y / kmap

Resumen: **W 21 COMPLETE + 7 QUEUED** · **X 2 RUNNING + 26 QUEUED + 0 COMPLETE** · W+X 21C+33Q+2R · **Y (fernandocarrerar) 3 COMPLETE + 1 QUEUED (gpu)** · **kmap 7 ERROR** (solo lectura) · wav continuo-kaggle **894** (conteo al inicio del censo).

| Cuenta | W (cpu/cpu2/gpu/tpu) | X (cpu/cpu2/gpu/tpu) | kmap |
|---|---|---|---|
| desintel | COMPLETE/COMPLETE/QUEUED/COMPLETE | QUEUED/QUEUED/QUEUED/QUEUED | ERROR |
| descargaintelectual | COMPLETE/COMPLETE/QUEUED/COMPLETE | QUEUED/QUEUED/QUEUED/QUEUED | ERROR |
| felipeoctavi0 | COMPLETE/COMPLETE/QUEUED/COMPLETE | QUEUED/QUEUED/QUEUED/QUEUED | ERROR |
| eduardolicatero | COMPLETE/COMPLETE/QUEUED/COMPLETE | QUEUED/QUEUED/QUEUED/QUEUED | ERROR |
| miguelmartinez119 | COMPLETE/COMPLETE/QUEUED/COMPLETE | QUEUED/QUEUED/QUEUED/QUEUED | ERROR |
| pabloalboreda | COMPLETE/COMPLETE/QUEUED/COMPLETE | **RUNNING**/QUEUED/QUEUED/QUEUED | ERROR |
| descargaintelectual7 | COMPLETE/COMPLETE/QUEUED/COMPLETE | **RUNNING**/QUEUED/QUEUED/QUEUED | ERROR |
| fernandocarrerar (Y) | Y: cpu COMPLETE, cpu2 COMPLETE, gpu QUEUED, tpu COMPLETE | — | — |

## Diff vs DM1 (dm1-censo.json)

- `DIFF_VS_DM1 [["desintel", "voicebox-x-tpu", "COMPLETE", "QUEUED"], ["descargaintelectual7", "voicebox-x-cpu", "QUEUED", "RUNNING"]]` — 2 cambios de estado, ambos en X.
- `DIFF_CUOTA_VS_DM1 []` — cero cambios de cuota (used/reserved/total/refresh) en 8/8.
- `WAV_DIFF_VS_DM1 0` — wav 894 = 894.

## Novedad real

**X pasa de 1R+26Q+1C a 2R+26Q+0C:** `descargaintelectual7/voicebox-x-cpu` arrancó (QUEUED→RUNNING, se suma a `pabloalboreda/voicebox-x-cpu` RUNNING) y `desintel/voicebox-x-tpu` volvió de COMPLETE a QUEUED (re-encolado, coherente con repush; no es regresión de cuota). W (21C+7Q), Y (3C+gpu QUEUED), kmap (7 ERROR intacto), cuota (0s/0s en 8/8, refresh 2026-12-19) y wav (894) sin cambio vs DM1.

Archivos: `dn1-censo.py`, `dn1-censo.log`, `dn1-censo.json`, `ESTADO-DN1.md` en `~/workspace/voicebox-apk/`.
