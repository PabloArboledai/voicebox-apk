# ESTADO-DM1 — Censo VOICEBOX SOLO KAGGLE

- Fecha censo: 2026-12-16 04:22:54 MST (11:22:54 UTC inicio, duración 327.7 s)
- Baseline DL: 04:20 MST Dec 16 — wav 894, X 1R+26Q+1C, Y fernandocarrerar 3C+gpu QUEUED, W 21C+7Q, kmap 7ERROR, cuota 0s/0s 8/8
- Ejecución: `cd ~/workspace/voicebox-apk && ~/.venv-kaggle/bin/python dm1-censo.py > dm1-censo.log 2>&1` → **rc=0**
- Evidencia: `py_compile=OK`, `RONDA 1 targets=75`, `RONDA 2 targets=0 elapsed=327.7s`, `restantes_exc 0`, `CENSO_DM1_DONE 327.7 s`
- Solo lectura Kaggle; cero cómputo en locales de Rubén; kmap intacto solo lectura, nunca tocado/cancelado; credenciales por ruta, nunca valores; nada en /tmp; sin push GitHub.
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

Resumen: **W 21 COMPLETE + 7 QUEUED** · **X 1 RUNNING + 26 QUEUED + 1 COMPLETE** · W+X 22C+33Q+1R · **Y (fernandocarrerar) 3 COMPLETE + 1 QUEUED (gpu)** · **kmap 7 ERROR** (solo lectura) · wav continuo-kaggle **894**.

| Cuenta | W (cpu/cpu2/gpu/tpu) | X (cpu/cpu2/gpu/tpu) | kmap |
|---|---|---|---|
| desintel | COMPLETE/COMPLETE/QUEUED/COMPLETE | QUEUED/QUEUED/QUEUED/**COMPLETE** | ERROR |
| descargaintelectual | COMPLETE/COMPLETE/QUEUED/COMPLETE | QUEUED/QUEUED/QUEUED/QUEUED | ERROR |
| felipeoctavi0 | COMPLETE/COMPLETE/QUEUED/COMPLETE | QUEUED/QUEUED/QUEUED/QUEUED | ERROR |
| eduardolicatero | COMPLETE/COMPLETE/QUEUED/COMPLETE | QUEUED/QUEUED/QUEUED/QUEUED | ERROR |
| miguelmartinez119 | COMPLETE/COMPLETE/QUEUED/COMPLETE | QUEUED/QUEUED/QUEUED/QUEUED | ERROR |
| pabloalboreda | COMPLETE/COMPLETE/QUEUED/COMPLETE | **RUNNING**/QUEUED/QUEUED/QUEUED | ERROR |
| descargaintelectual7 | COMPLETE/COMPLETE/QUEUED/COMPLETE | QUEUED/QUEUED/QUEUED/QUEUED | ERROR |
| fernandocarrerar (Y) | Y: cpu COMPLETE, cpu2 COMPLETE, gpu QUEUED, tpu COMPLETE | — | — |

## Diff vs DL (dl1-censo.json)

- `DIFF_VS_DL1 []` — cero cambios de estado W/X/Y/kmap.
- `DIFF_CUOTA_VS_DL1 []` — cero cambios de cuota (used/reserved/total/refresh) en 8/8.
- `WAV_DIFF_VS_DL1 0` — wav 894 = 894.

## Novedad real

**Ninguna.** Estado idéntico al baseline DL: el único RUNNING sigue siendo `pabloalboreda/voicebox-x-cpu`, el único X COMPLETE sigue siendo `desintel/voicebox-x-tpu`, los 7 W-gpu + Y-gpu siguen QUEUED sin quemar cuota GPU/TPU (0s/0s en 8/8), kmap sigue 7 ERROR intacto y wav sigue en 894. Sin avance ni regresión medible en esta ronda.

Archivos: `dm1-censo.py`, `dm1-censo.log`, `dm1-censo.json`, `ESTADO-DM1.md` en `~/workspace/voicebox-apk/`.
