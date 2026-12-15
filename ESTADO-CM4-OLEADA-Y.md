# ESTADO-CM4 — Oleada Y VOICEBOX solo Kaggle (cuentas con saldo)

Fecha: 2026-12-15 desde 14:10 MST · Workspace: `~/workspace/voicebox-apk`
Orden Rubén 14:10 MST: usar YA cuentas Kaggle con saldo para generar voces.

## Estado: 🟢 oleada Y empujada a fernandocarrerar (única sin VoiceBox según CM3), 4/4 QUEUED verificado

- Leído: `ESTADO-CL.md`, `ESTADO-CM2.md`, `servicio/batch-x-kaggle/generar-x.py`,
  `x-kaggle-push-sdk.py` (fix anti-carrera AT), `x-repush-loop.sh`, `x-kaggle-vigilante.py`.
- Oleadas W/X existentes: 7 cuentas conocidas
  (`desintel, descargaintelectual, felipeoctavi0, eduardolicatero, miguelmartinez119,
  pabloalboreda, descargaintelectual7`) — excluidas por defecto en Y, NO duplicadas.
- Vigilante pid5017 / repush pid5108: vivos únicos, no parados ni duplicados por CM4.
- CM3 cerró ~14:20 MST (`ESTADO-CM3-CENSO-TOTAL.md`): 8 cuentas distintas con saldo
  completo GPU 6 h + TPU 20 h c/u (refresh 2026-12-19Z); única SIN VoiceBox =
  `fernandocarrerar` (principal, `~/.kaggle/kaggle.json`). Las otras 7 ya tienen X
  corriendo: no duplicadas. CM4 empujó Y solo a fernandocarrerar.
- Cero cómputo en locales de Rubén, credenciales solo por ruta (nunca valores),
  nada en `/tmp`, kmap no tocado ni leído.

## Oleada Y preparada (parametrizada por lista de cuentas)

| pieza | ruta | qué hace |
|---|---|---|
| generador | `servicio/batch-y-kaggle/generar-y.py` | por cuenta nueva: 4 kernels `voicebox-y-{cpu,cpu2,gpu,tpu}`, 12 jobs/kernel (6 voces × 2 textos), 42 voces rotadas (permutación coprima por tipo, distinta a W/X, cobertura 42/42 por tipo entre 7 cuentas), textos frescos `y-motivadora`/`y-resumen` con `{hora}` Ciudad Juárez (kernel UTC-7), plantilla probada de `generar-x.py` (F5-Spanish, refs Opus 32k b64) |
| push | `y-kaggle-push-sdk.py` | idempotente; antes de cada cuenta: cuota GPU/TPU en vivo (saldo>0 para gpu/tpu) + ningún `voicebox-{w,x,y}-*` RUNNING/QUEUED (si hay, SKIP cuenta) + re-verificación por slug + fix anti-carrera COMPLETE sin marker <2h. Credencial resuelta por ruta (`--accounts-file` con `store`+`index`, `~/.kaggle/testing-accounts.json`, `~/.kaggle/kaggle.json`, `--cred-file`), valor solo en memoria |
| wrapper lock | `y-oleada.sh` | push SOLO bajo lock `kaggle-testing` vía `orch.py run` (patrón `x-repush-loop.sh`, timeout 3600) |

Uso en cuanto CM3 publique la lista (archivo JSON con usernames u objetos
`{username, store, index}` sin valores):

```bash
cd ~/workspace/voicebox-apk
bash y-oleada.sh --accounts-file <lista-cm3.json> --check-only   # cuota+status, sin push
bash y-oleada.sh --accounts-file <lista-cm3.json>                # push bajo lock
# o directo: bash y-oleada.sh --accounts user1,user2,...
```

## Verificación CM4 (sin push, sin red Kaggle)

- `py_compile` OK (`y-kaggle-push-sdk.py`, `generar-y.py`), `bash -n y-oleada.sh` OK.
- Dry-run generador `--accounts desintel,cuenta-prueba-y1,cuenta-prueba-y2 --dry-run`:
  `desintel` excluida (conocida W/X), 2 cuentas → 8 kernels, 96 jobs, 12 jobs/kernel,
  sin escribir archivos.
- Cobertura rotación: permutación 42/42 y cobertura 42/42 por tipo (cpu/cpu2/gpu/tpu)
  entre 7 cuentas; `{hora}` presente en ambos textos.
- Resolver de credenciales: cuenta desconocida → `sin-resolver` (SKIP, no inventa);
  cálculo de saldo probado (21600−3600−1800=16200 s).

## Tabla cuenta/kernel/estado

Push bajo lock `kaggle-testing` fence 197, 14:24–14:35 MST (`cm4-y-push2.log`).
Antes de empujar: cuota en vivo GPU saldo 21600 s / TPU 72000 s, refresh
2026-12-19Z; previos voicebox w/x/y 12/12 ERROR 403 (kernel inexistente, sin
VoiceBox en curso, consistente con CM3). Primer intento 14:19 MST (fence 196)
interrumpido por timeout de herramienta antes de cualquier push y con auth clásica
mal pasada como api_token; corregido a username+password (patrón CM3) + previos en
paralelo + abortar si cuota falla, y relanzado en background.

| cuenta | kernel | jobs | push | estado POST / verificación |
|---|---|---|---|---|
| fernandocarrerar | `voicebox-y-cpu` (id 152446871) | 12 | 🟢 ok v1 14:29 MST | QUEUED (`data {}`) |
| fernandocarrerar | `voicebox-y-cpu2` (id 152447120) | 12 | 🟢 ok v1 | QUEUED |
| fernandocarrerar | `voicebox-y-gpu` (id 152447359, T4) | 12 | 🟢 ok v1 | QUEUED |
| fernandocarrerar | `voicebox-y-tpu` (id 152447612, TpuV5E8) | 12 | 🟢 ok v1 14:34 MST | QUEUED |

- Total Y: 4 kernels, 48 jobs, 24 voces distintas en esta cuenta (6/kernel,
  rotación 42). URLs: `https://www.kaggle.com/code/fernandocarrerar/voicebox-y-{cpu,cpu2,gpu,tpu}`.
- Verificación independiente 14:35–14:39 MST `--check-only` bajo lock fence 199
  (`cm4-y-check.log`): cuota saldo completo otra vez, y-cpu/cpu2/gpu/tpu **QUEUED
  4/4**, w/x ERROR 403; idempotencia probada: re-check = `skip-en-curso`, sin re-push.
- Evidencia: `cm4-y-push.log` (intento interrumpido), `cm4-y-push2.log`,
  `cm4-y-check.log`, `audios/continuo-kaggle/push-y-sdk.json`,
  `servicio/batch-y-kaggle/particiones-y.json`, kernels en
  `servicio/batch-y-kaggle/y-{cpu,cpu2,gpu,tpu}/fernandocarrerar/`,
  destinos `audios/continuo-kaggle/fernandocarrerar-voicebox-y-*` (`.ultimo-push`).
- Vigilante pid5017 / repush pid5108 vivos únicos todo el turno, no parados ni
  duplicados; oleadas W/X intactas. Nota relevo: el vigilante X solo vigila las 7
  cuentas/slugs w/x — la descarga de Y (fernandocarrerar) necesita vigilancia propia
  cuando pase a COMPLETE (no creada por CM4 para no duplicar loops sin orden).
