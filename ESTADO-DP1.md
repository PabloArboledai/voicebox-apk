# DP1 censo VOICEBOX SOLO KAGGLE — 06:03–06:20 MST Dec 16

Adaptación do1→dp1 (mismo método, 75 targets W/X/Y/kmap+cuota 8 cuentas), py_compile OK con `~/.venv-kaggle/bin/python`. Intento 1 (06:03 MST): ronda 1 con 35 restantes_exc por errores de proxy/conexión a api.kaggle.com (evidencia `dp1-censo-intento1.log/.json`); resume `DP1_RESUME=1` 06:14–06:20 MST reutilizó los ok y rehízo los 35 → **rc=0, 75/75, restantes_exc 0, quota_ok 8/8**. Evidencia: `dp1-censo.log` / `dp1-censo.json`. Solo lectura: sin push, sin cancelar, kmap intacto solo lectura, cero cómputo locales de Rubén, credenciales solo por ruta nunca valores, nada en /tmp.

- W 21 COMPLETE + 7 QUEUED (w-gpu QUEUED 7/7) sin cambio vs DO1.
- X 7 RUNNING + 21 QUEUED + 0 COMPLETE. RUNNING: desintel x-cpu, felipeoctavi0 x-tpu, eduardolicatero x-cpu+x-tpu, miguelmartinez119 x-tpu, pabloalboreda x-tpu, descargaintelectual7 x-cpu.
- Y fernandocarrerar cpu/cpu2/tpu COMPLETE, gpu QUEUED.
- kmap 7 ERROR solo lectura intacto, nunca tocado.
- WAV 894 (diff 0 vs DO1).

## Tabla cuenta/cuota/uso (quemada 0 en 8/8, refresh 2026-12-19)

| Cuenta | GPU quemada/total | TPU quemada/total | X |
|---|---|---|---|
| fernandocarrerar | 0s/21600s | 0s/72000s | Y 3C+gpu QUEUED |
| desintel | 0s/21600s | 0s/72000s | x-cpu RUNNING, resto QUEUED |
| descargaintelectual | 0s/21600s | 0s/72000s | 4 QUEUED |
| felipeoctavi0 | 0s/21600s | 0s/72000s | x-tpu RUNNING, resto QUEUED |
| eduardolicatero | 0s/21600s | 0s/72000s | x-cpu+x-tpu RUNNING, cpu2/gpu QUEUED |
| miguelmartinez119 | 0s/21600s | 0s/72000s | x-tpu RUNNING, resto QUEUED |
| pabloalboreda | 0s/21600s | 0s/72000s | x-tpu RUNNING, cpu/cpu2/gpu QUEUED |
| descargaintelectual7 | 0s/21600s | 0s/72000s | x-cpu RUNNING, resto QUEUED |

Saldo GPU 6h + TPU 20h c/u (reserved 0s en 8/8); w/x/y-gpu QUEUED, Kaggle sigue sin ceder GPU.

## Diff vs DO1

- felipeoctavi0 voicebox-x-tpu QUEUED→RUNNING
- eduardolicatero voicebox-x-tpu QUEUED→RUNNING
- miguelmartinez119 voicebox-x-tpu QUEUED→RUNNING
- pabloalboreda voicebox-x-cpu COMPLETE→QUEUED
- X total: 4R+23Q+1C (DO1) → 7R+21Q+0C (DP1). W/Y/kmap sin cambio.
- Diff cuota vs DO1 vacío (quemada GPU/TPU 0s/0s en 8/8, refresh 2026-12-19). WAV 894→894.
