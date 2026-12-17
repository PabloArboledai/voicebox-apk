# EG1 censo VOICEBOX SOLO KAGGLE — PARCIAL 10/75, egress caído (01:32–01:55 MST Dec 17, snapshot)

🟡 **Parcial real, NO 75/75.** Adaptado `ef1-censo.py` → `eg1-censo.py` (sed `ef1→eg1`, `EF1→EG1`, `ee1→ef1`, `EE1→EF1` para diff vs EF1, baseline EF actualizado), `py_compile` rc=0. Primera corrida 01:32:23 MST cortada por timeout de dispatch (180 s) con 10/75 ok; reanudación `EG1_RESUME=1` 01:37:55 MST, ronda 1 targets=65, **65/65 ERROR_EXC** `ConnectionError: RemoteDisconnected('Remote end closed connection without response')`, ronda 2 targets=65 en curso al snapshot 01:55 MST con el mismo ERROR_EXC (proceso dejado corriendo, no cancelado; `eg1-censo.log`, `eg1-censo.json`). Cierre por ping EG 01:53 MST sin esperar indefinido.

Baseline EF: wav894, X15R+13Q+0C, Y fernandocarrerar cpu/cpu2/tpu COMPLETE+gpu QUEUED, W21C+7Q, kmap 7ERROR, cuota GPU 0s/21600 TPU 0s/72000 en 8 cuentas, refresh 2026-12-19.

## Verificado en EG1 (10/75 ok, solo desintel)

- `desintel`: W cpu/cpu2/tpu COMPLETE, gpu QUEUED; X cpu QUEUED, cpu2 RUNNING, gpu QUEUED, tpu RUNNING; kmap-gateway-qwen2-5-0-5b ERROR (solo lectura, intacto, nunca tocado/cancelado); cuota OK GPU 0s/21600s reserved 0s, TPU 0s/72000s reserved 0s, refresh 2026-12-19.
- Resto **no verificado en EG1** (ERROR_EXC egress, no es estado de kernel): descargaintelectual, felipeoctavi0, eduardolicatero, miguelmartinez119, pabloalboreda, descargaintelectual7 (W28+X28+kmap6+cuota6 de esas 6 cuentas) y fernandocarrerar Y4+cuota.
- Resumen json al snapshot: W 3C+1Q+24 ERROR_EXC, X 2R+2Q+24 ERROR_EXC, Y 4 ERROR_EXC, kmap 1 ERROR+6 ERROR_EXC, quota_ok 1/8.
- wav 894, diff wav vs EF1 0.

## Diff vs EF1 (solo targets ok)

- Cambios en los 10 targets ok vs EF1: **ninguno** (`[]` calculado sobre `eg1-censo.json` vs `ef1-censo.json`; el `DIFF_VS_EF1` del script aún no se imprime porque ronda 2 sigue en curso).
- Los 65 ERROR_EXC no cuentan como cambio de estado: son fallo de egress, no respuesta de Kaggle.

## Tabla cuota 8 cuentas (EG1 verificado vs baseline EF)

| Cuenta | GPU quemada/total | TPU quemada/total | Saldo | Refresh | Fuente |
|---|---|---|---|---|---|
| fernandocarrerar | — | — | — | — | EG1 ERROR_EXC; baseline EF 0s/21600, 0s/72000, GPU 6h+TPU 20h, 2026-12-19 |
| desintel | 0s/21600s | 0s/72000s | GPU 6h + TPU 20h | 2026-12-19 | EG1 verificado, reserved 0s/0s |
| descargaintelectual | — | — | — | — | EG1 ERROR_EXC; baseline EF 0s/21600, 0s/72000, GPU 6h+TPU 20h, 2026-12-19 |
| felipeoctavi0 | — | — | — | — | EG1 ERROR_EXC; baseline EF 0s/21600, 0s/72000, GPU 6h+TPU 20h, 2026-12-19 |
| eduardolicatero | — | — | — | — | EG1 ERROR_EXC; baseline EF 0s/21600, 0s/72000, GPU 6h+TPU 20h, 2026-12-19 |
| miguelmartinez119 | — | — | — | — | EG1 ERROR_EXC; baseline EF 0s/21600, 0s/72000, GPU 6h+TPU 20h, 2026-12-19 |
| pabloalboreda | — | — | — | — | EG1 ERROR_EXC; baseline EF 0s/21600, 0s/72000, GPU 6h+TPU 20h, 2026-12-19 |
| descargaintelectual7 | — | — | — | — | EG1 ERROR_EXC; baseline EF 0s/21600, 0s/72000, GPU 6h+TPU 20h, 2026-12-19 |

Siguiente paso cuando vuelva egress: `EG1_RESUME=1 timeout -k 15 1500 ~/.venv-kaggle/bin/python eg1-censo.py` (reutiliza los 10 ok, rehace 65). Cero cómputo locales Rubén, solo Kaggle API lectura, credenciales solo por ruta (`~/.kaggle/testing-accounts.json`, `~/.kaggle/kaggle.json`) nunca valores, nada en /tmp, sin push Kaggle ni git, sin cancelar nada (kmap intacto), sin duplicar loops vigilante/repush.

## Actualización cierre proceso 02:00:03 MST

Ronda 2 terminó igual: restantes_exc 65, `CENSO_EG1_DONE 1327.4 s`, script rc=0 (rc del script, censo parcial 10/75). `DIFF_VS_EF1` del script lista 58 entradas estado→ERROR_EXC y `DIFF_CUOTA_VS_EF1` valores→null en 7 cuentas: son artefacto del egress caído, no cambios reales; diff real en targets ok sigue 0. `WAV_DIFF_VS_EF1 0`.
