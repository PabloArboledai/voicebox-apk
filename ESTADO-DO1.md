# DO1 censo VOICEBOX SOLO KAGGLE — 05:27–05:40 MST Dec 16

Hijo DO1 frenado por aviso de riesgo de ejecución; el coordinador ejecutó directo con la autorización permanente de Rubén (adaptación dn1→do1, py_compile OK, rc=0, 75/75 targets, restantes_exc 0, quota_ok 8/8). Evidencia: do1-censo.log / do1-censo.json.

- W 21 COMPLETE + 7 QUEUED (w-gpu QUEUED 7/7) sin cambio.
- X 4 RUNNING + 23 QUEUED + 1 COMPLETE. COMPLETE nuevo vs DN: pabloalboreda voicebox-x-cpu (ya con 18 wav/marker). RUNNING: desintel x-cpu, eduardolicatero x-cpu, pabloalboreda x-tpu, descargaintelectual7 x-cpu.
- Y fernandocarrerar cpu/cpu2/tpu COMPLETE, gpu QUEUED.
- kmap 7 ERROR solo lectura intacto, nunca tocado.
- WAV 894.

## Tabla cuenta/cuota/uso (quemada 0 en 8/8, refresh 2026-12-19)

| Cuenta | GPU quemada/total | TPU quemada/total | X |
|---|---|---|---|
| fernandocarrerar | 0s/21600s | 0s/72000s | Y 3C+gpu QUEUED |
| desintel | 0s/21600s | 0s/72000s | x-cpu RUNNING, resto QUEUED |
| descargaintelectual | 0s/21600s | 0s/72000s | 4 QUEUED |
| felipeoctavi0 | 0s/21600s | 0s/72000s | 4 QUEUED |
| eduardolicatero | 0s/21600s | 0s/72000s | x-cpu RUNNING, resto QUEUED |
| miguelmartinez119 | 0s/21600s | 0s/72000s | 4 QUEUED |
| pabloalboreda | 0s/21600s | 0s/72000s | x-cpu COMPLETE, x-tpu RUNNING, cpu2/gpu QUEUED |
| descargaintelectual7 | 0s/21600s | 0s/72000s | x-cpu RUNNING, resto QUEUED |

Saldo GPU 6h + TPU 20h c/u; w/x/y-gpu QUEUED, Kaggle sigue sin ceder GPU. Diff cuota vs DN vacío. Credenciales solo por ruta nunca valores, cero locales.
