# ESTADO-BU2 VOICEBOX SOLO KAGGLE — descarga (2026-12-15 02:02–02:41 MST)

- Alcance: descarga solo COMPLETE X28 (7 cuentas × cpu/tpu/cpu2/gpu) sin marker Y sin wav previos a `audios/continuo-kaggle/`, staging `bu2-staging/`, RIFF doble lectura, guarda anti-duplicado estricta (si wav/marker ya en destino SKIP; re-verificación antes de descargar/mover; no reintentar DL staging si marker apareció durante DL). Oleadas solo vía repush existente bajo lock; cero push directo BU2. Cero cómputo locales de Rubén, solo Kaggle, cero audios no-Kaggle, credenciales solo por ruta `~/.kaggle/testing-accounts.json` nunca valores.
- Baseline BT: wav840, bytes912,947,296, RIFF840/840, markers31, espera0, X5C+5R+18Q. Verificado BU2 inicio 02:02 MST idéntico (wav840, bytes912,947,296, markers31, .part0, espera0, cero 0B, RIFF840). Vigilante pid301327 / repush pid303358 únicos vivos al inicio, no duplicados ni parados.
- Adaptación `bt2-download.py`/`bt2-watch.sh` → `bu2-download.py`/`bu2-watch.sh` (+ `bu2-relaunch-repush.sh`, `bu2-watch-resume.sh`), `py_compile`/`bash -n` OK, sin residuos bt2 salvo mención de origen en docstring. `bu2-staging/` nunca se creó: ningún COMPLETE elegible sin wav previo.

## Incidente runtime restart ~02:19 MST (recuperado, sin duplicar)
- Barrido 2 original (inicio 02:17 MST) interrumpido por reinicio del runtime: solo línea ANTES en `bu2-download-2-interrumpido-runtime.log`. Vigilante 301327, repush 303358 y bu2-watch murieron con el reinicio (verificado: sin procesos).
- Relanzados únicos con guarda anti-duplicado 02:21 MST vía `bu2-relaunch-repush.sh`: vigilante pid4714, repush pid4716. Barridos 2–3 reanudados vía `bu2-watch-resume.sh` (log en `bu2-watch.log`). Nada parado por BU2; cero duplicados en todo momento.

## Barridos BU2 (3/3 rc=0, cero descargas BU2 por anti-duplicado)
- Barrido 1 02:03–02:08 MST rc=0: status 11R+16Q+1C. COMPLETE desintel x-cpu2 (18 wav previos, sin marker, con `.espera-descarga`) → `SKIP_restauracion_vigilante_wav_ya_en_destino_no_duplicar`. ANTES=DESPUÉS wav840 bytes912,947,296 RIFF840/840 markers31 .part0 espera1.
- Barrido 2 (reanudado) 02:21–02:29 MST rc=0: status 11R+16Q+1C. COMPLETE desintel x-cpu2 → mismo SKIP anti-duplicado. ANTES=DESPUÉS idéntico (espera1).
- Barrido 3 02:35–02:40 MST rc=0: status 10R+16Q+2C. COMPLETE descargaintelectual7 x-tpu y desintel x-cpu2 (18 wav previos c/u sin marker) → SKIP anti-duplicado ambos. ANTES=DESPUÉS idéntico (espera1).

## Oleadas repush (solo loop existente bajo lock, cero push directo BU2)
- REPUSH 1 fence161 02:00 MST (09:00 UTC): `PUSH_DONE 28`, sin PUSH (desintel x-cpu2 `SKIP complete-sin-descargar (vigilante primero)`, resto queued/running).
- REPUSH 1 (tras relanzamiento) fence162 02:21 MST (09:21 UTC): `PUSH_DONE 28`, sin PUSH (mismo SKIP desintel x-cpu2).

## Cierre verificado 02:41 MST (doble lectura idéntica)
- wav840, bytes912,947,296, RIFF840/840, markers31, .part0, espera1, cero wav 0B.
- `.espera-descarga` (1): `desintel-voicebox-x-cpu2` (COMPLETE con 18 wav previos; restauración de marker queda al vigilante).
- Loops únicos vivos al cierre: vigilante pid4714, repush pid4716. No duplicados, nada parado por BU2.

## Novedad real
- 🟡 SÍ en estado Kaggle, NO en audios: X pasó de baseline 5C+5R+18Q a 1C+11R+16Q (barridos 1–2) y 2C+10R+16Q (barrido 3, nuevo COMPLETE descargaintelectual7 x-tpu, ya con wav en destino); espera0→1 (desintel x-cpu2); runtime restart 02:19 MST mató loops y se relanzaron únicos. Audios idénticos a baseline: wav840/bytes912,947,296/RIFF840/840/markers31/.part0, cero descargas BU2 por anti-duplicado.
- Evidencia: `bu2-watch.log`, `bu2-download-{1,2,3}.log`/`.json`, `bu2-download-2-interrumpido-runtime.log`, `bu2-download.py`, `bu2-watch.sh`, `bu2-watch-resume.sh`, `bu2-relaunch-repush.sh`, `bu-repush.log` (fence161/162), `audios/continuo-kaggle/vigilante-x.log`.
- Pendiente relevo BV: próximos COMPLETE entre X RUNNING/QUEUED + espera1 (desintel x-cpu2); vigilante pid4714/repush pid4716 únicos, no duplicar.
