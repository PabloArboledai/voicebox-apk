# ESTADO-BT2 VOICEBOX SOLO KAGGLE — relevo BS (2026-12-15 01:08–01:34 MST, cierre escalado 01:32)

- Alcance: descarga solo COMPLETE X28 sin marker Y sin wav previos a `audios/continuo-kaggle/`, staging `bt2-staging/`, RIFF doble lectura, anti-duplicado estricto (re-verificación destino/marker antes de descargar y antes de mover; vigilante paralelo). Oleadas solo vía repush existente bajo lock; cero push directo BT2. Cero cómputo locales Rubén, solo Kaggle, cero audios no-Kaggle, kmap intacto (no tocado), credenciales solo por ruta `~/.kaggle/testing-accounts.json` nunca valores, nada parado.
- Baseline relevo BS: wav840, bytes912,947,296, RIFF840/840, markers31, espera2, X7R+18Q+3C, COMPLETE con wav previos sin marker SKIP anti-duplicado. Vigilante pid3100/repush pid9200 únicos vivos, no duplicados ni parados.
- Adaptación `bs2b-download.py`/`bs2b-watch.sh`/`bs2b-relaunch-repush.sh` → `bt2-download.py`/`bt2-watch.sh`/`bt2-relaunch-repush.sh`, grep sin residuos `bs2`, `py_compile`/`bash -n` OK. `bt2-staging/` no se creó: ningún COMPLETE elegible sin wav previo.

## Novedad al inicio (vigilante, no BT2)
- Vigilante pid3100 DL rc=0 01:04–01:05 MST (08:04–08:05 UTC) de desintel x-cpu, miguelmartinez119 x-cpu2 y descargaintelectual x-cpu2: restauró 3 markers, markers31→34, wav/bytes sin cambio (18 wav previos c/u). Doble lectura BT2 01:09 MST idéntica: wav840, bytes912,947,296, RIFF840/840, markers34, .part0, espera2, cero wav 0B.

## Barridos BT2 (rc=0 los 2, cero descargas BT2)
- Barrido 1 01:09–01:15 MST rc=0: status observados 5R+18Q+2C + 3 SKIP_marker (sin status). COMPLETE descargaintelectual x-tpu y pabloalboreda x-cpu2, 18 wav previos c/u sin marker → `SKIP_restauracion_vigilante_wav_ya_en_destino_no_duplicar`. SKIP_marker: desintel x-cpu, descargaintelectual x-cpu2, miguelmartinez119 x-cpu2. ANTES=DESPUÉS wav840 bytes912,947,296 RIFF840/840 markers34 .part0 espera2.
- Entre barridos: markers34→31 (01:17–01:19 MST, oleada repush fence159 consumió markers de los 3 re-push) →33 (01:23 MST, vigilante DL rc=0 descargaintelectual x-tpu 209.0s y pabloalboreda x-cpu2 201.8s, 08:23 UTC, restauró 2 markers; espera pasa a esos 2).
- Barrido 2 01:24–01:26 MST rc=0: status observados 7R+19Q+0C + 2 SKIP_marker (descargaintelectual x-tpu, pabloalboreda x-cpu2). Cero COMPLETE, cero DL. ANTES=DESPUÉS wav840 bytes912,947,296 RIFF840/840 markers33 .part0 espera2.

## Oleadas repush (solo loop existente bajo lock)
- REPUSH 3 fence159 01:17 MST (08:17 UTC, expira 08:22 UTC): PUSH desintel x-cpu v6, descargaintelectual x-cpu2 v5, miguelmartinez119 x-cpu2 v6; `PUSH_DONE 28`. Cero push directo BT2.

## Cierre verificado 01:34 MST (doble lectura idéntica)
- wav840, bytes912,947,296, RIFF840/840, markers33, .part0, espera2, cero wav 0B.
- `.espera-descarga` (2): descargaintelectual-voicebox-x-tpu, pabloalboreda-voicebox-x-cpu2 (con marker restaurado por vigilante 01:23 MST).
- Loops únicos vivos al cierre: vigilante pid3100, repush pid9200. No duplicados, nada parado.

## Pendiente relevo
- 🟠 Barrido 3 NO esperado por cierre escalado 01:32 MST: `bt2-watch.sh` (pid132054) sigue vivo en espera hasta min 28 (~01:37 MST) y lo ejecutará solo; relevo debe recoger `bt2-download-3.log`/`.json` y `bt2-watch.log` sin duplicar watch/vigilante/repush. Próximos COMPLETE entre los RUNNING/QUEUED X (barrido 2: 7R+19Q) + espera2.

## Novedad real
- 🟡 SÍ en estado Kaggle/markers, NO en audios: markers31→34 (vigilante 01:04–01:05) →31 (repush fence159, 3 PUSH v6/v5/v6) →33 (vigilante DL x-tpu/x-cpu2 01:23 MST); espera2 cambió de dueños (desintel/miguel → descargaintelectual-tpu/pablo-cpu2); barrido 2 sin COMPLETE (7R+19Q observados). Audios idénticos a baseline: wav840/bytes912,947,296/RIFF840/840/.part0, cero descargas BT2 por anti-duplicado.
- Evidencia: `bt2-watch.log`, `bt2-download-{1,2}.log`/`.json`, `bt2-download.py`, `bt2-watch.sh`, `bt2-relaunch-repush.sh`, `bs-repush.log` (fence159), `audios/continuo-kaggle/vigilante-x.log` (DL 08:04–08:05 y 08:23 UTC).

## Actualización post-cierre: barrido 3 completado solo (01:37–01:41 MST)
- Barrido 3 rc=0: status observados 7R+20Q+0C + 1 SKIP_marker (descargaintelectual x-tpu). Cero COMPLETE, cero descargas BT2. ANTES wav840 bytes912,947,296 RIFF840/840 markers33 .part0 espera2 → DESPUÉS markers31 espera0 (resto idéntico).
- Oleada repush REPUSH 4 fence160 01:39 MST (08:39 UTC): PUSH descargaintelectual x-tpu v6, pabloalboreda x-cpu2 v5; `PUSH_DONE 28`. Solo loop existente, cero push directo BT2.
- Doble lectura independiente post-barrido3 idéntica: wav840, bytes912,947,296, RIFF840/840, markers31, .part0, espera0, cero wav 0B.
- `bt2-watch.sh` terminó rc=0 01:41 MST (ya no pendiente). Vigilante pid3100/repush pid9200 únicos vivos, nada parado. Evidencia: `bt2-download-3.log`/`.json`, `bt2-watch.log`, `bs-repush.log` fence160.
