# ESTADO-CB2 — descarga VOICEBOX SOLO KAGGLE

- Fecha: 2026-12-15, Ciudad Juárez (MST, UTC-7). Horas de `cb2-watch.log` en MST; horas dentro de `cb2-download-*.log/.json` en UTC (restar 7 h = MST).
- Comando: `cd ~/workspace/voicebox-apk && bash cb2-watch.sh`
- Inicio: 2026-12-15 06:49:36 MST (markers=31, wav=840). Fin: 2026-12-15 07:11:11 MST. **CB2_WATCH_RC=0** (duración 1.295.659 ms ≈ 21,6 min).
- Alcance: 3 barridos X28 (7 cuentas × `voicebox-x-cpu/x-tpu/x-cpu2/x-gpu`), solo COMPLETE sin marker `.descargado` a `audios/continuo-kaggle/`, anti-duplicado (marker o ≥18 wav ⇒ SKIP antes de status/DL). Cero locales de Rubén, cero audios no-Kaggle, cero push directo.
- Credenciales solo por ruta: `~/.kaggle/testing-accounts.json` (valores nunca impresos).
- Vigilante/repush existentes NO duplicados ni parados (solo lectura en cada barrido): `106060 x-kaggle-vigilante.py`, `107099 bash x-repush-loop.sh` vivos al inicio, en los 3 barridos y al cierre (07:12 MST). Oleadas solo vía ese repush existente bajo su lock.

## Barridos

| Barrido | Inicio MST | Fin MST | rc | Antes (wav/markers/espera) | Después (wav/markers/espera) | Acciones X28 |
|---|---|---|---|---|---|---|
| 1 | 06:49:36 | 06:51:27 | 0 | 840 / 31 / 2 | 840 / 31 / 2 | 21 SKIP_18wav + 7 NO_COMPLETE |
| 2 | 07:00:29 | 07:01:15 | 0 | 840 / 34 / 2 | 840 / 34 / 2 | 18 SKIP_18wav + 3 SKIP_marker + 7 NO_COMPLETE |
| 3 | 07:10:28 | 07:11:11 | 0 | 840 / 31 / 0 | 840 / 31 / 0 | 21 SKIP_18wav + 7 NO_COMPLETE |

- `bytes_wav=912947296`, `riff_wave=840/840`, `part=0` en los 3 barridos (antes=después en cada uno).
- Los 7 NO_COMPLETE de cada barrido son los 7 `voicebox-x-gpu` (desintel, descargaintelectual, felipeoctavi0, eduardolicatero, miguelmartinez119, pabloalboreda, descargaintelectual7): status SDK rc=0 `QUEUED {}` en los 3 barridos, sin DL.
- Los 3 SKIP_marker del barrido 2: `desintel/voicebox-x-tpu`, `felipeoctavi0/voicebox-x-cpu2`, `eduardolicatero/voicebox-x-cpu2`.

## Descargas

- **Descargas CB2 nuevas: 0.** Ningún candidato llegó COMPLETE sin marker/wav, así que no hubo `kernels output`, ni MOVIDO, ni marker escrito por CB2. Correcto por anti-duplicado: los 21 x-cpu/x-tpu/x-cpu2 ya tenían 18 wav en destino en cada barrido.
- Movimiento de markers ajeno a CB2 (vigilante/repush, no atribuido a CB2): 31 → 33 a las 07:00:29 MST → 34 al conteo del barrido 2 → 31 a las 07:09:28 MST (espera-descarga 2 → 0 entre barrido 2 y 3). Wav nunca cambió: 840 todo el ciclo.

## Cierre verificado (07:12:23 MST)

- `audios/continuo-kaggle/`: wav=840, markers `.descargado`=31, `.part`=0, `.espera-descarga`=0.
- Evidencia: `cb2-watch.log`, `cb2-download-{1,2,3}.log`, `cb2-download-{1,2,3}.json` en `~/workspace/voicebox-apk/`.
- Pendiente real: los 7 `voicebox-x-gpu` siguen QUEUED en Kaggle; cuando pasen a COMPLETE sin marker, el vigilante existente o un próximo barrido los baja sin duplicar. Sin acción local ni push directo desde CB2.
