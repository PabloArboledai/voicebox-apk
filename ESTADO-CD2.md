# ESTADO-CD2 — descarga VOICEBOX SOLO KAGGLE (CD2b)

- Fecha: 2026-12-15, Ciudad Juárez (MST, UTC-7). Horas de `cd2-watch.log` en MST; horas dentro de `cd2-download-*.log/.json` en UTC (restar 7 h = MST).
- Adaptación: `cc2-download.py`/`cc2-watch.sh` → `cd2-download.py`/`cd2-watch.sh` (staging `cd2-staging`, salidas `cd2-download*`, pids vigilante 365245/repush 365846 tras restart daemon; hijos previos muertos, no se duplicó nada). Verificación sha256 contra `manifest*.json` de staging si existe, heredada de CC2. Solo X28, sin W.
- Comando: `cd ~/workspace/voicebox-apk && bash cd2-watch.sh` (watch pid375323).
- Inicio: 2026-12-15 07:55:34 MST (markers=31, wav=840, espera=1). Fin: 2026-12-15 08:16:20 MST. **3 barridos rc=0**.
- Alcance: 3 barridos X28 (7 cuentas × `voicebox-x-cpu/x-tpu/x-cpu2/x-gpu`), solo COMPLETE sin marker `.descargado` y sin wav previos a `audios/continuo-kaggle/`, staging + RIFF doble + sha256 staging/final (y contra manifest si existe), marker solo tras verificar. Guarda anti-duplicado estricta: marker o ≥18 wav ⇒ SKIP antes de status/DL; re-chequeo antes/durante DL y antes de mover.
- Cero cómputo locales de Rubén, cero audios no-Kaggle, cero push directo a Kaggle, kmap no tocado. Credenciales solo por ruta: `~/.kaggle/testing-accounts.json` (valores nunca impresos).
- Vigilante/repush existentes NO duplicados ni parados (solo lectura en cada barrido): `365245 x-kaggle-vigilante.py`, `365846 bash x-repush-loop.sh` vivos únicos al inicio, en los 3 barridos y al cierre (08:18 MST, elapsed ~25 min). Oleadas solo vía ese repush existente bajo su lock `kaggle-testing`.

## Barridos

| Barrido | Inicio MST | Fin MST | rc | Antes (wav/markers/espera) | Después (wav/markers/espera) | Acciones X28 |
|---|---|---|---|---|---|---|
| 1 | 07:55:34 | 07:57:27 | 0 | 840 / 31 / 1 | 840 / 31 / 1 | 21 SKIP_18wav + 7 NO_COMPLETE |
| 2 | 08:06:31 | 08:07:32 | 0 | 840 / 31 / 1 | 840 / 31 / 1 | 21 SKIP_18wav + 7 NO_COMPLETE |
| 3 | 08:15:36 | 08:16:20 | 0 | 840 / 31 / 1 | 840 / 31 / 1 | 21 SKIP_18wav + 7 NO_COMPLETE |

- `bytes_wav=912947296`, `riff_wave=840/840`, `part=0` en los 3 barridos (antes=después en cada uno), igual que el baseline CC salvo espera 0→1.
- Los 7 NO_COMPLETE de cada barrido son los 7 `voicebox-x-gpu` (desintel, descargaintelectual, felipeoctavi0, eduardolicatero, miguelmartinez119, pabloalboreda, descargaintelectual7): status SDK rc=0 `QUEUED {}` en los 3 barridos, sin DL.
- `espera_descarga=1`: `audios/continuo-kaggle/descargaintelectual7-voicebox-x-cpu/.espera-descarga` (14:50 UTC, previo a CD2; ese kernel salió COMPLETE en repush pero ya tiene 18 wav en destino, así que CD2 hizo SKIP_18wav anti-duplicado y no tocó el marker/espera; lo restaura el vigilante existente).

## Descargas / duplicados

- **Descargas CD2 nuevas: 0. Duplicados: 0.** Ningún candidato llegó COMPLETE sin marker/wav, así que no hubo `kernels output`, ni staging creado, ni MOVIDO, ni marker escrito por CD2. Correcto por anti-duplicado: los 21 x-cpu/x-tpu/x-cpu2 ya tenían 18 wav en destino en cada barrido (SKIP antes de status/DL).
- Sin movimiento ajeno durante CD2: markers 31 y wav 840 constantes todo el ciclo (07:55–08:16 MST).

## Cierre verificado (08:18 MST)

- `audios/continuo-kaggle/`: wav=840, bytes_wav=912,947,296, RIFF/WAVE=840/840, markers `.descargado`=31, `.part`=0, `.espera-descarga`=1.
- Vigilante pid365245 y repush pid365846 vivos únicos al cierre.
- Evidencia: `cd2-watch.log`, `cd2-watch-stdout.log`, `cd2-watch.pid`, `cd2-download-{1,2,3}.log`, `cd2-download-{1,2,3}.json`, `cd2-download.py`, `cd2-watch.sh` en `~/workspace/voicebox-apk/`.
- Pendiente real: los 7 `voicebox-x-gpu` siguen QUEUED en Kaggle; cuando pasen a COMPLETE sin marker/wav, el vigilante existente o un próximo barrido los baja sin duplicar. Sin acción local ni push directo desde CD2.
