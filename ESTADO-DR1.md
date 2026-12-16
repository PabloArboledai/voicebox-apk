# DR1 censo VOICEBOX SOLO KAGGLE — 11:05-11:13 MST Dec 16 rc=0
**Novedad real: SÍ en Kaggle (X 9R+19Q+0C → 17R+9Q+2C), NO audios nuevos (WAV 894, diff 0).**
- Ejecución: `cd ~/workspace/voicebox-apk && ~/.venv-kaggle/bin/python dr1-censo.py > dr1-censo.log 2>&1` rc=0, 75/75 targets, restantes_exc 0, quota_ok 8/8, duración 332.0 s. Log `dr1-censo.log`, json `dr1-censo.json`. Primera corrida cortada por timeout de herramienta a ~20/75; relanzada en background y completada rc=0 sin duplicar trabajo Kaggle (solo lectura).
- Conteos: W 21C+7Q sin cambio; X 17R+9Q+2C; Y fernandocarrerar cpu/cpu2/tpu COMPLETE, gpu QUEUED (3C+1Q); kmap 7 ERROR solo lectura intacto, nunca tocado/cancelado.
- WAV 894, diff vs DQ1 0.

## Tabla cuenta/cuota (quemada / total, refresh 2026-12-19)
| Cuenta | GPU quemada | TPU quemada | Saldo |
|---|---|---|---|
| fernandocarrerar | 0s/21600s res 0s | 0s/72000s res 0s | GPU 6h + TPU 20h |
| desintel | 0s/21600s res 0s | 0s/72000s res 0s | GPU 6h + TPU 20h |
| descargaintelectual | 0s/21600s res 0s | 0s/72000s res 0s | GPU 6h + TPU 20h |
| felipeoctavi0 | 0s/21600s res 0s | 0s/72000s res 0s | GPU 6h + TPU 20h |
| eduardolicatero | 0s/21600s res 0s | 0s/72000s res 0s | GPU 6h + TPU 20h |
| miguelmartinez119 | 0s/21600s res 0s | 0s/72000s res 0s | GPU 6h + TPU 20h |
| pabloalboreda | 0s/21600s res 0s | 0s/72000s res 0s | GPU 6h + TPU 20h |
| descargaintelectual7 | 0s/21600s res 0s | 0s/72000s res 0s | GPU 6h + TPU 20h |

## Diff vs DQ1 (12 transiciones, todas en X)
- QUEUED→RUNNING (10): desintel x-cpu2; descargaintelectual x-cpu, x-cpu2; felipeoctavi0 x-cpu, x-cpu2; eduardolicatero x-cpu2; miguelmartinez119 x-cpu, x-cpu2; pabloalboreda x-cpu2; descargaintelectual7 x-cpu2.
- RUNNING→COMPLETE (2, primeros X COMPLETE): pabloalboreda x-tpu; descargaintelectual7 x-cpu.
- Sin cambio: W 21C+7Q, Y 3C+gpu QUEUED, kmap 7 ERROR, cuota DIFF_CUOTA_VS_DQ1 [], WAV_DIFF_VS_DQ1 0.
- w/x/y-gpu siguen QUEUED en todas: Kaggle sigue sin ceder GPU; cuota GPU/TPU quemada 0s en 8/8.
- Solo lectura Kaggle, cero cómputo locales Rubén, credenciales por ruta nunca valores, nada en /tmp, sin push GitHub/Kaggle.
