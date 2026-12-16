# DS1 censo VOICEBOX SOLO KAGGLE — 11:35–11:42 MST Dec 16 rc=0

**Novedad real: SÍ en Kaggle (X 17R+9Q+2C → 17R+8Q+3C), NO audios nuevos (wav 894, diff 0).**

- Hijo DS1 se frenó por aviso de riesgo de ejecución; el coordinador ejecutó directo con la autorización permanente de Rubén (adaptación `dr1-censo.py`→`ds1-censo.py`, `py_compile` OK), sin parar nada.
- Ejecución: `~/.venv-kaggle/bin/python ds1-censo.py > ds1-censo.log 2>&1` rc=0, 75/75 targets, restantes_exc 0, quota_ok 8/8, duración 391.8 s. Log `ds1-censo.log`, json `ds1-censo.json`.
- Conteos: W 21C+7Q sin cambio; X 17R+8Q+3C; Y fernandocarrerar cpu/cpu2/tpu COMPLETE, gpu QUEUED (3C+1Q); kmap 7 ERROR solo lectura intacto, nunca tocado/cancelado.
- Diff vs DR1 (2 transiciones, ambas desintel): `voicebox-x-cpu` RUNNING→COMPLETE; `voicebox-x-tpu` QUEUED→RUNNING. `DIFF_CUOTA_VS_DR1 []`, `WAV_DIFF_VS_DR1 0`.
- w/x/y-gpu siguen QUEUED en todas: Kaggle sigue sin ceder GPU.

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

- Solo lectura Kaggle, cero cómputo en locales de Rubén, cero audios no-Kaggle, credenciales por ruta nunca valores, nada en `/tmp`, sin push Kaggle/GitHub, sin descargas.
