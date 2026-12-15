# ESTADO-CE2 — descarga VOICEBOX SOLO KAGGLE (CE2)

- Fecha: 2026-12-15, Ciudad Juárez (MST, UTC-7). Horas de `ce2-watch.log` en MST; horas dentro de `ce2-download-*.log/.json` en UTC (restar 7 h = MST).
- Adaptación: `cd2-download.py`/`cd2-watch.sh` → `ce2-download.py`/`ce2-watch.sh` (solo renombre CD2→CE2/cd2→ce2: staging `ce2-staging`, salidas `ce2-download*`/`ce2-watch*`; lógica intacta, verificada con `diff`, `py_compile rc=0`, `bash -n rc=0`). Solo X28.
- Comando: `cd ~/workspace/voicebox-apk && bash ce2-watch.sh` — **ce2_watch_rc=0**.
- Inicio: 2026-12-15 08:21:53 MST (baseline CD: wav=840, RIFF/WAVE=840, markers=31, espera=1). Fin: 2026-12-15 08:42:55 MST. **3 barridos rc=0**.
- Alcance: 3 barridos X28 (7 cuentas × `voicebox-x-cpu/x-tpu/x-cpu2/x-gpu`), solo COMPLETE sin marker `.descargado` y sin 18 wav previos en `audios/continuo-kaggle/`, staging + RIFF doble + sha256 staging/final (y contra manifest si existe), marker solo tras verificar. Guarda anti-duplicado estricta: marker o ≥18 wav ⇒ SKIP antes de status/DL; si ya hay wav/marker en destino SKIP, sin reintentar contra el vigilante (re-chequeo antes/durante DL y antes de mover).
- Cero cómputo locales de Rubén, cero audios no-Kaggle, cero push directo a Kaggle, kmap no tocado, nada de trabajo en `/tmp`. Credenciales solo por ruta: `~/.kaggle/testing-accounts.json` (valores nunca impresos).
- Vigilante/repush existentes NO duplicados ni parados (solo lectura en cada barrido): `365245 x-kaggle-vigilante.py`, `365846 bash x-repush-loop.sh` vivos únicos al inicio, en los 3 barridos y al cierre (08:43 MST). Oleadas solo vía ese repush existente bajo su lock.

## Barridos

| Barrido | Inicio MST | Fin MST | rc | Antes (wav/markers/espera) | Después (wav/markers/espera) | Acciones X28 |
|---|---|---|---|---|---|---|
| 1 | 08:21:53 | 08:23:29 | 0 | 840 / 31 / 1 | 840 / 31 / 1 | 21 SKIP_18wav + 7 NO_COMPLETE |
| 2 | 08:32:32 | 08:32:58 | 0 | 840 / 32 / 1 | 840 / 32 / 1 | 20 SKIP_18wav + 1 SKIP_marker + 7 NO_COMPLETE |
| 3 | 08:42:00 | 08:42:55 | 0 | 840 / 31 / 2 | 840 / 31 / 2 | 21 SKIP_18wav + 7 NO_COMPLETE |

- `bytes_wav=912947296`, `riff_wave=840/840`, `part=0` en los 3 barridos (antes=después en cada uno: CE2 no movió nada).
- Los 7 NO_COMPLETE de cada barrido son los 7 `voicebox-x-gpu` (desintel, descargaintelectual, felipeoctavi0, eduardolicatero, miguelmartinez119, pabloalboreda, descargaintelectual7): status SDK rc=0 `QUEUED {}` en los 3 barridos, sin DL.
- Movimiento ajeno entre barridos (vigilante/repush existentes, no CE2): markers 31→32 antes del barrido 2 (el SKIP_marker fue `descargaintelectual7 voicebox-x-cpu`), y markers 32→31 con espera 1→2 antes del barrido 3; al cierre las 2 `.espera-descarga` son `eduardolicatero-voicebox-x-cpu` y `eduardolicatero-voicebox-x-tpu` (15:39 UTC = 08:39 MST). CE2 hizo SKIP anti-duplicado en todos esos destinos (18 wav ya en destino) y no tocó markers/esperas.

## Descargas / duplicados

- **Descargas CE2 nuevas: 0. Duplicados: 0.** Ningún candidato llegó COMPLETE sin marker/wav, así que no hubo `kernels output`, ni `ce2-staging` creado, ni MOVIDO, ni marker escrito por CE2. Correcto por anti-duplicado: los 21 x-cpu/x-tpu/x-cpu2 ya tenían 18 wav (o marker) en destino en cada barrido (SKIP antes de status/DL).

## Cierre verificado (08:43 MST)

- `audios/continuo-kaggle/`: **wav final=840**, bytes_wav=912,947,296, RIFF/WAVE=840/840, markers `.descargado`=31, `.part`=0, `.espera-descarga`=2.
- Vigilante pid365245 y repush pid365846 vivos únicos al cierre.
- Evidencia: `ce2-watch.log`, `ce2-watch-stdout.log`, `ce2-download-{1,2,3}.log`, `ce2-download-{1,2,3}.json`, `ce2-download.py`, `ce2-watch.sh` en `~/workspace/voicebox-apk/`.
- Pendiente real: los 7 `voicebox-x-gpu` siguen QUEUED en Kaggle; cuando pasen a COMPLETE sin marker/wav, el vigilante existente o un próximo barrido los baja sin duplicar. Sin acción local ni push directo desde CE2.
