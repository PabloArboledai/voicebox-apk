# ESTADO-CM2 — descarga VOICEBOX solo Kaggle

Fecha: 2026-12-15 13:14–13:50 MST · Workspace: `~/workspace/voicebox-apk` · Destino: `audios/continuo-kaggle/`

## Resultado: 🟢 3 barridos X28 rc=0, 0 descargas CM2, 0 duplicados

- Baseline tarea: wav840, markers31, `.part`0, espera1. Verificado CM2 inicio
  13:15 MST (doble lectura idéntica): wav840, bytes912,947,296, RIFF840/840,
  markers31, `.part`0, espera1 (`descargaintelectual7-voicebox-x-tpu`), cero 0B.
- Vigilante pid3367 / repush pid3368 vivos únicos al arranque, no duplicados
  ni parados por CM2. Interrupción externa ~13:32 MST (SIGTERM al watch en
  el barrido 2 y muerte de ambos loops; conteo intacto wav840/markers31/
  `.part`0, espera2): reanudación con `cm2-watch-resume.sh` 13:36 MST,
  relanzamiento único de cada loop tras re-chequeo pgrep exacto
  (vigilante pid5017, repush pid5108, únicos 1/1 al cierre 13:50 MST) y
  barrido 2 rehecho. Intento interrumpido conservado en
  `cm2-download-2-interrumpido.log` (21 SKIP_18wav + 6/7 x-gpu QUEUED).
- Adaptación `cl2-download.py`/`cl2-watch.sh` → `cm2-download.py`/`cm2-watch.sh`
  (sed cl2→cm2/CL2→CM2 + baseline CM2 en docstring/comentario + `export
  TZ=America/Ciudad_Juarez` para logs MST); validación `py_compile` OK +
  `bash -n` OK antes de ejecutar.
- Guarda anti-duplicado intacta: descarga SOLO COMPLETE sin marker y sin
  18 wav previos; SKIP si marker `.descargado` o ≥18 wav en destino antes de
  status/DL; re-chequeo tras status, antes/durante DL y antes de mover
  (no reintentar si el vigilante ya puso wav/marker); staging `cm2-staging` +
  RIFF doble + sha256 staging/final (+manifest si aplica), marker solo tras
  verificar. Sin candidatos COMPLETE descargables, no se creó `cm2-staging`.
- Oleadas solo vía repush existente bajo lock `kaggle-testing`; cero push
  directo a Kaggle, cero cómputo en locales de Rubén, solo Kaggle, cero
  audios no-Kaggle, kmap no tocado, credenciales por ruta
  (`~/.kaggle/testing-accounts.json`) nunca impresas, nada en `/tmp`,
  no push GitHub.

## Barridos (X28 = 7 cuentas × cpu/cpu2/gpu/tpu)

| barrido | inicio MST | fin MST | rc | descargas | SKIP_18wav | SKIP_marker | NO_COMPLETE (x-gpu QUEUED) |
|---|---|---|---|---|---|---|---|
| 1/3 | 13:16 | 13:19 | 0 | 0 | 21 | 0 | 7 |
| 2/3 (rehecho; 1er intento 13:26 interrumpido SIGTERM ~13:32) | 13:36 | 13:38 | 0 | 0 | 21 | 0 | 7 |
| 3/3 | 13:47 | 13:48 | 0 | 0 | 21 | 0 | 7 |

- Los 7 `voicebox-x-gpu` QUEUED en los 3 barridos (status SDK rc=0);
  cpu/cpu2/tpu (21) ya con 18 wav en destino en los 3 barridos.
- Rotación propia de los loops durante el turno (no de CM2, 0 DL):
  espera 1→2 (se sumó `descargaintelectual-voicebox-x-cpu`); markers31 y
  wav840/bytes912,947,296 estables en los 3 barridos.
- Evidencia: `cm2-download.py`, `cm2-watch.sh`, `cm2-watch-resume.sh`,
  `cm2-watch.log`, `cm2-watch-stdout.log`, `cm2-download-{1,2,3}.log/.json`,
  `cm2-download-2-interrumpido.log`, `cm2-download.json`.

## Conteo final (doble lectura 13:49–13:50 MST, idéntica)

| métrica | valor |
|---|---|
| wav | 840 |
| bytes wav | 912,947,296 |
| RIFF/WAVE | 840/840 |
| markers `.descargado` | 31 |
| `.part` | 0 |
| espera `.espera-descarga` | 2 (`descargaintelectual7-voicebox-x-tpu`, `descargaintelectual-voicebox-x-cpu`) |
| wav 0B | 0 |
| descargas CM2 | 0 |
| duplicados | 0 |

Sin commit/push GitHub (commitea el coordinador con recibo). Relevo: próximos
COMPLETE entre los X en curso y los 7 x-gpu QUEUED; vigilante pid5017/repush
pid5108 vivos únicos sin duplicar.
