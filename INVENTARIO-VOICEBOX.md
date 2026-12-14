# INVENTARIO VOICEBOX — recuperación sin ASUS

- Fecha: 2026-12-11 12:53–13:15 MST (Ciudad Juárez). Coordinador A, frente VOICEBOX-APK.
- Orden: Rubén 12:50 MST Dec 11 (relay WhatsApp). ASUS **no buscada ni tocada** (apagada/inaccesible). Nada compilado en local. Nada de trabajo en /tmp. Cero valores de credenciales en este documento.
- Partes: `inventario-partes/01-local.md`, `02-respaldos-drive-malla.md`, `03-malla.md`, `04-catalogo-conversacion.md`, `06-muestras-locales.md` + integraciones buscadores WhatsApp 13:02/13:12/13:14 MST.

## Veredicto en una línea

🟡 **No hay código/modelos/voces Voicebox recuperables en Drive, Lenovo, HP CPU ni VM local** (solo stubs, lanzadores, la conversación completa y 3 WAV de `mi_voz`). **La recuperación real = repo GitHub `PabloArboledai/Kaggle-Omni-AI-Cluster` (master `ca0d20f`) + kernel Kaggle `desintel/kaggle-omni-voicebox-server-f5-tts-real` + dataset `desintel/voicebox-web-assets` + reimplementación desde la conversación respaldada.**

## Qué era el Voicebox original

| Pieza | Detalle verificado |
|---|---|
| Modelo | **F5-TTS Spanish-F5 (jpgallegoar)**, Flow Matching ODE, ~1.7B params, clonación zero-shot. Rechazo explícito de TTS robóticos/Kokoro |
| Cómputo | Kaggle GPU **Dual Tesla T4** (~30-32 GB VRAM), 8 cuentas federadas / ~240 h GPU semanales, **Preemption Push** (`sys.exit(0)` CPU vía API para consumo cero) |
| Kernel | `desintel/kaggle-omni-voicebox-server-f5-tts-real` COMPLETE 7 nov; cancelado en pabloalboreda/descargaintelectual. Otros: `desintel/voicebox-worker-07654f24`, `omni-worker-voicebox-descargaintelectual` |
| Dataset | `desintel/voicebox-web-assets` (también en descargaintelectual; único dataset en ambas cuentas según memoria) |
| Bridge | `voicebox_official_bridge` FastAPI/uvicorn puerto **17493**, dominio `voicebox.civer.cloud`; comando: `uvicorn services.voicebox_official_bridge:app --host 0.0.0.0 --port 17493` |
| Consola | FastAPI puerto **17520**, `consoleapi.civer.cloud` (Sovereign Studio); Task Pod :17500 |
| API | Compatible ElevenLabs/OpenAI: `GET /v1/voices`, `GET /v1/voices/{id}[/sample]`, `POST /v1/text-to-speech/{id}[/stream]`, `POST /v1/audio/speech`, `POST /v1/voices/enroll\|add`, `POST /v1/audio/clean-and-enhance`, `GET /v1/kaggle/status`, `GET /health`. Auth por header (valores nunca reproducidos) |
| Voces | Catálogo **42 = 14 estudio (`studio_master_24khz`) + 28 creadores (`youtube_curated_24khz`)**, hasta 61.33 dB SNR. La cifra «26+14=40» fue una etapa anterior |
| Perfil audio | `cinema_320`: upsampling 24→48 kHz, 24-bit PCM, crossfade 40 ms, EBU R128 |
| Repo/proyecto | `github.com/PabloArboledai/Kaggle-Omni-AI-Cluster` master `ca0d20f`; proyecto físico histórico en ASUS `C:\Users\asus\OneDrive - Universidad Veracruzana\Escritorio\Kaggle\` (solo referencia, no buscar ahí) |
| Piezas nombradas | `core/voicebox_api_keys.py`, `core/civer_sovereign_client_sdk.py`, `tools/civer_client_sdk.py`, `tools/cluster_surgical_controller.py`, `tools/consoleapi_immortal_sentinel.py`, `kaggle_worker_kernel.py`, `storage/voicebox_presets/` (.json+.wav), `storage/api_keys_vault.json` |

## Tabla de hallazgos (ruta | tamaño | fecha | contenido)

| Fuente/ruta | Tamaño | Fecha | Contenido / estado |
|---|---:|---|---|
| VM `~/workspace/kaggle-models-monorepo/docs/conversations-md/asus/Proyecto Voicebox Antigravity con Kaggle__1283fbb0.md` | 2.849.508 B, 46.815 líneas | 2026-12-03 | 🟢 Fuente principal: arquitectura, comandos, código pegado, catálogo 42/42 (JSON en L19223) |
| VM `~/workspace/voicebox-apk/catalogo-voces.json` | 6,6 KB | 2026-12-11 13:13 MST | 🟢 Catálogo extraído: 42 voces `{name,id,source}` (detalle en `04-catalogo-conversacion.md`) |
| VM `~/workspace/mesh-shared-vault/voice_recordings/` (3 WAV `mi_voz`) | 564.820 B | 2026-10-03 | 🟢 Única voz clonable local: procesada 6,82 s 24 kHz + crudas 3,07 s y 1,88 s. **Copiadas a `recuperado/muestras-mi-voz/`** con sha256 verificados contra parte 06 |
| VM `~/workspace/mesh-shared-vault/PROCESAR_VOCES_VOICEBOX.bat` | 654 B | 2026-12-03 | 🟢 Pipeline VAD+trim+normalización+Whisper → `mi_voz_bank.json`. Copiado a `recuperado/` |
| VM `~/workspace/mesh-shared-vault/scripts/launch_voicebox_bridge_subterranean.vbs` | 330 B | 2026-12-03 | 🟢 Lanzador oculto del bridge :17493. Copiado a `recuperado/` |
| VM `~/workspace/parity/sample-az-civer-voicebox-remote-api-sdk.md` | 6.709 B | 2026-11-29 | 🟡 SDK API remota. **Contiene llaves viejas en claro: riesgo registrado, NO copiado, valores nunca reproducidos** |
| VM `~/workspace/civercode-learnings/samples/asus-voicebox-kaggle.jsonl` | 3.128.100 B | 2026-11-30 | 🟡 Muestra de la conversación; no copiada (posibles credenciales incrustadas) |
| VM monorepo `docs/KAGGLE_FLEET.md` / `BACKUP_RECOVERY.md` / `ASUS_EVACUATION_PLAN.md` | 18.028 / 25.496 / 11.975 B | 2026-11-30 | 🟢 Estado kernels por cuenta; **P0: la fuente del kernel NO está en el monorepo** (`kernels/` no existe) — coordinador C la extrae con `kaggle kernels pull` |
| VM `~/memory/2026-12-01..09.md` | — | dic 2026 | 🟢 93 menciones, casi todas dataset `voicebox-web-assets`; 2026-12-05 bridge :17493 vivo en ASUS (histórico) |
| Lenovo `C:\Voicebox\server.py` + `server.js` | 1.462 + 904 B | 2026-09-30 | 🟡 Stub puerto 8000, `/api/tts` solo responde ONLINE. Sin modelo ni síntesis. Copiado a `recuperado/malla/lenovo/` (sha256 en parte 03) |
| Lenovo resto (home, Documents, Desktop, Downloads, raíces C:–F:) | — | 2026-12-11 | 🔴 Sin otro `*voice*`. Solo directorios Kaggle y trabajo APK de hoy |
| Drive `calamaro_andres:Backups_Cluster_Master/ASUS/2026-11-29_18-50/` (+ `EMERGENCIA-FORMATO-2026-12-08/`, `Desktop-asus/`, `Users/`) y `hola_planets:` | — | 2026-12-11 | 🔴 Sin resultados por nombre `voicebox` en niveles 1–3 ni rutas esperadas. Listado recursivo total inviable (millones de objetos, 2 intentos detenidos ~7 y ~5 min): ausencia en profundidad no afirmable, sí en niveles superiores |
| HP CPU | — | 2026-12-11 | 🟡 Parte 03 (~12:54 MST): no respondía por SSH/daemon/LAN. Parte 02 (~13:00 MST): respondió; sin `C:\Voicebox` ni `*voice*` en C: ni perfil. Búsqueda profunda no hecha |
| ThinkPad | — | 2026-12-11 | 🔴 No verificable por nuestras rutas (SSH proxy EOF rc=255, daemon :20199 timeout, LAN :22/:20199 timeout desde Lenovo). No es «apagada»: inaccesible. Reintentar cuando vuelva |
| HP One | — | 2026-12-11 | 🔴 No responde (consistente con apagado 2026-12-11). Sin verificar |
| GitHub `PabloArboledai/Kaggle-Omni-AI-Cluster` master `ca0d20f` | — | — | 🟠 Referencia verificada en conversación/buscadores; clon shallow de verificación en curso al cierre (`recuperado/cluster-repo/` aún vacío 13:12 MST). Siguiente paso: confirmar contenido (código bridge/consola, presets) al clonar |
| Kaggle kernel `desintel/kaggle-omni-voicebox-server-f5-tts-real` | — | COMPLETE 7 nov | 🟠 Fuente a extraer por coordinador C (`kaggle kernels pull`) |
| Kaggle dataset `desintel/voicebox-web-assets` (+ descargaintelectual) | — | — | 🟠 Presets/activos de las 42 voces según referencias; sin muestra local de ninguna de las 42. Descarga queda para coordinador Kaggle |
| VM `~/.kaggle/testing-accounts.json` | 13 entradas | — | 🟢 Solo ruta registrada; nunca valores |

## Catálogo de voces: ¿recuperado o reimplementar?

- 🟢 **Nombres/ids 42/42 recuperados** de la conversación (JSON L19223) → `catalogo-voces.json`. Incluye las 7 internacionales que la lista truncada L6131 omitía (`johanna_de`, `liziqi_zh`, `shiyin_zh`, `simone_giertz_en`, `vanessa_hill_en`, `scilabus_fr`, `yuka_kinoshita_ja`).
- 🔴 **Audios de referencia/presets de las 42: cero en local/Drive/Lenovo/HP CPU.** Dependen del dataset `voicebox-web-assets` (y/o repo). Si el dataset no trae los presets, hay que re-cosechar/reimplementar el catálogo.
- 🟢 **`mi_voz` sí tiene muestra local** (3 WAV, ver tabla): voz clonable para arrancar hoy.

## Cuentas Kaggle (solo rutas/nombres, nunca valores)

- desintel: primario F5-TTS, 29.91/30 h GPU, refresh 2026-12-12.
- descargaintelectual, felipeoctavi0, eduardolicatero, miguelmartinez119, pabloalboreda: activas, 30 h GPU c/u.
- nubeplay7 y eduardo_ramirez: NO Kaggle.
- Tokens: `~/.kaggle/testing-accounts.json` en esta VM (13 entradas) / bóveda. Nunca en repo/chat/inventario.

## Reglas aplicadas

- ASUS prohibida; CiverCode no tocado; nada compilado local; nada en /tmp.
- **Discos Lenovo (Rubén 13:07 MST):** nada nuestro en C:, prohibido el disco 2 TB de Mercado Libre. Este inventario fue solo lectura en malla y descargas a esta VM: cero escritura en Lenovo. Toda descarga/instalación futura en Lenovo: verificar espacio por disco y elegir disco con espacio ≠ C: y ≠ 2 TB ML, documentando el elegido.
- Llaves viejas en claro en `~/workspace/parity/`: solo ruta/riesgo registrados.

## Qué se recuperó vs qué se reimplementa

**Recuperado 🟢:** arquitectura completa documentada; catálogo 42/42 (ids/nombres); API compatible ElevenLabs/OpenAI especificada; lanzadores `.bat`/`.vbs`; stub Lenovo; 3 WAV + banco `mi_voz`; slugs kernel/dataset y cuentas.

**A recuperar de fuera 🟠:** código fuente real (repo `Kaggle-Omni-AI-Cluster`), fuente del kernel desintel (coordinador C, `kaggle kernels pull`), presets/activos 42 voces (dataset `voicebox-web-assets`).

**A reimplementar 🔵:** lo que no aparezca en repo/kernel/dataset: bridge :17493, consola :17520, gobernanza de cuota/Preemption Push, perfil `cinema_320`, y re-cosecha de voces del catálogo si faltan presets.

## Tiempos

12:53 MST arranque → 12:54 local/malla → 13:00 respaldos Drive → 13:02/13:07/13:12/13:14 integraciones → 13:15 MST cierre inventario (~22 min).

## Actualización 13:34 MST — repo clonado y verificado (parte 02-github-drive)

- 🟢 **Clon verificado** `~/workspace/voicebox-apk/recuperado/Kaggle-Omni-AI-Cluster/`: HEAD `708d36a` (más nuevo que `ca0d20f`), 792 MB, 3.409 archivos. Nada del repo ejecutado.
- 🟢 **Catálogo 42 voces COMPLETO en el repo, no hay que reimplementarlo ni re-cosecharlo:** `storage/voicebox_presets/` = 163 archivos (42 JSON + 121 WAV, ~44 MB según parte 02); los 42 JSON coinciden con los ids de `04-catalogo-conversacion.md`. Verificado por conteo directo 13:34 MST.
- 🟢 **Código en el repo:** `services/voicebox_official_bridge.py` (103 KB), `kernels/voicebox_server/` (`kernel-metadata.json`, `voicebox_notebook.ipynb`, `voicebox_worker.py`).
- 🔴 Riesgo llaves (solo ruta, valores no leídos): `recuperado/Kaggle-Omni-AI-Cluster/storage/api_keys_vault.json` además del SDK en `~/workspace/parity/`.
- 🔴 GitHub API search: `context deadline exceeded` (egress degradado, no ausencia). Drive rclone desde VM: `i/o timeout` proxy contra googleapis; por Lenovo sin `voicebox` en niveles 1–3.
- **Veredicto actualizado:** recuperación real ya en mano = repo clonado (código + presets 42 voces) + kernel/dataset desintel por extraer (coordinador C) + reimplementación solo de lo que falte al levantar.
