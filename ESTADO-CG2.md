# ESTADO-CG2 — descarga VOICEBOX SOLO KAGGLE (CG2)

- Fecha: 2026-12-15, Ciudad Juárez (MST, UTC-7). Horas de `cg2-watch.log` en MST; horas dentro de `cg2-download-*.log/.json` en UTC (restar 7 h = MST).
- Baseline CF (relevo): wav840 en `audios/continuo-kaggle/`, bytes912,947,296, RIFF840/840, markers31, .part0, espera0, X2C+14R+12Q.
- **Discrepancia al arranque (lectura propia 09:16–09:17 MST): markers=32 (no 31) y vigilante/repush MUERTOS (no vivos)** — VM reiniciada ~09:11 MST (uptime ~5 min al chequear; `vigilante-x.log` parado 09:11:56 MST). El +1 marker era `felipeoctavi0-voicebox-x-tpu` (DL del vigilante previo 09:11 MST, antes de morir), no de CG2. wav seguía 840.
- Adaptación: `cf2-download.py`/`cf2-watch.sh` → `cg2-download.py`/`cg2-watch.sh` (renombre CF2→CG2/cf2→cg2: staging `cg2-staging`, salidas `cg2-download*`/`cg2-watch*`; docstring/comentario actualizados con baseline y loops muertos; verificado con `diff`, `py_compile rc=0`, `bash -n rc=0`, sin restos cf2 ni `/tmp`). Solo X28.
- Comando: `cd ~/workspace/voicebox-apk && bash cg2-watch.sh` — **cg2_watch_rc=0**.
- Inicio: 2026-12-15 09:17:12 MST. Fin: 2026-12-15 09:37:55 MST. **3 barridos rc=0**.
- Alcance: 3 barridos X28 (7 cuentas × `voicebox-x-cpu/x-tpu/x-cpu2/x-gpu`), solo COMPLETE sin marker `.descargado` y sin wav completos previos en `audios/continuo-kaggle/`, staging + RIFF doble + sha256 staging/final (y contra manifest si existe), marker solo tras verificar. Guarda anti-duplicado estricta: marker o ≥18 wav ⇒ SKIP antes de status/DL; si ya hay wav/marker en destino SKIP, sin reintentar contra el vigilante (re-chequeo antes/durante DL y antes de mover; si el vigilante pone marker no se reintenta).
- Cero cómputo locales de Rubén, cero audios no-Kaggle, cero push directo a Kaggle, kmap no tocado, nada parado, nada de trabajo en `/tmp`. Credenciales solo por ruta: `~/.kaggle/testing-accounts.json` (valores nunca impresos).
- Vigilante/repush: muertos al arranque, **relanzados únicos** por `cg2-watch.sh` con re-chequeo pgrep exacto antes de lanzar (no duplicados): vigilante pid7369, repush pid7554, vivos únicos (conteo pgrep exacto 1 y 1) en los 3 barridos y al cierre (09:38 MST). Oleadas solo vía ese repush existente bajo su lock (`orch.py run kaggle-testing`), cero push directo desde CG2.

## Barridos

| Barrido | Inicio MST | Fin MST | rc | Antes (wav/markers/espera) | Después (wav/markers/espera) | Acciones X28 |
|---|---|---|---|---|---|---|
| 1 | 09:17:19 | 09:19:17 | 0 | 840 / 32 / 0 | 840 / 32 / 0 | 20 SKIP_18wav + 1 SKIP_marker + 7 NO_COMPLETE |
| 2 | 09:27:30 | 09:28:14 | 0 | 840 / 31 / 0 | 840 / 31 / 0 | 21 SKIP_18wav + 7 NO_COMPLETE |
| 3 | 09:37:15 | 09:37:55 | 0 | 840 / 31 / 0 | 840 / 31 / 0 | 21 SKIP_18wav + 7 NO_COMPLETE |

- `bytes_wav=912947296`, `riff_wave=840/840`, `part=0` en los 3 barridos (antes=después en cada uno: CG2 no movió nada).
- Los 7 NO_COMPLETE de cada barrido son los 7 `voicebox-x-gpu` (desintel, descargaintelectual, felipeoctavi0, eduardolicatero, miguelmartinez119, pabloalboreda, descargaintelectual7): status SDK rc=0 `QUEUED {}` en los 3 barridos, sin DL.
- El SKIP_marker del barrido 1 fue `felipeoctavi0 voicebox-x-tpu`.
- Movimiento ajeno entre barridos (vigilante/repush relanzados, no CG2): markers 32→31 entre el barrido 1 y el 2 (detectado en la espera 09:20→09:21 MST); en los barridos 2–3 ese destino ya dio SKIP_18wav. CG2 hizo SKIP anti-duplicado en todos y no tocó markers.

## Descargas / duplicados

- **Descargas CG2 nuevas: 0. Duplicados: 0.** Ningún candidato llegó COMPLETE sin marker/wav, así que no hubo `kernels output`, ni `cg2-staging` creado, ni MOVIDO, ni marker escrito por CG2. Correcto por anti-duplicado: los 21 x-cpu/x-tpu/x-cpu2 ya tenían 18 wav (o marker) en destino en cada barrido (SKIP antes de status/DL).

## Cierre verificado (09:38 MST)

- `audios/continuo-kaggle/`: **wav final=840**, bytes_wav=912,947,296, RIFF/WAVE=840/840, markers `.descargado`=31, `.part`=0, `.espera-descarga`=0, wav 0B=0.
- Vigilante pid7369 y repush pid7554 vivos únicos al cierre (relanzados únicos al arranque por estar muertos tras el reinicio de la VM; nunca duplicados ni parados por CG2).
- Evidencia: `cg2-watch.log`, `cg2-watch-stdout.log`, `cg2-download-{1,2,3}.log`, `cg2-download-{1,2,3}.json`, `cg2-download.py`, `cg2-watch.sh` en `~/workspace/voicebox-apk/`.
- Pendiente real: los 7 `voicebox-x-gpu` siguen QUEUED en Kaggle y los X RUNNING del baseline aún no cerraron COMPLETE sin marker/wav; cuando lo hagan, el vigilante existente o un próximo barrido los baja sin duplicar. Sin acción local ni push directo desde CG2.
