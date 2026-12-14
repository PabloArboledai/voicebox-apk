# VOICEBOX-APK — EGRESS por malla + re-lanzamiento generador

Fecha: 2026-12-11 13:05–14:02 MST. Sin ASUS, sin AWS/fleet, nada parado,
ningún secreto impreso (solo rutas/nombres). Repo Cluster recuperado: solo
lectura de texto plano, no se ejecutó git/scripts dentro del clon.

## Semáforo

| Tema | Estado | Medida |
|---|---|---|
| Egress esta VM | 🔴 | Previo (INFRA-KAGGLE.md): timeouts 20–60 s a kaggle/github |
| HP One (preferido) | 🔴 | `mesh.py whoami hp-one` timeout 60 s, `proxy: EOF before headers`, rc=124 |
| Lenovo egress | 🟢 | `curl.exe -m 15` kaggle.com **200** en 0,53 s; github.com **200** en 0,50 s; git 2.56, kaggle CLI presente (`~\.local\bin\kaggle.exe`) |
| Regla discos Lenovo | 🟢 | C: SISTEMA 118,4 GB / 6,7 libres · D: DATOS 465,7 / 11,8 · **F: MEDIA-1TB 931,5 / 762,8 libres (usado)** · I: SSD 1953,1 / 1873 (2 TB, evitado). Todo el trabajo en `F:\voicebox-apk-egress\`; lo que cayó en C: al inicio (clon+credenciales) se movió a F: y C: quedó limpio verificado |
| Repo Cluster | 🟢 | `git ls-remote` master=`708d36af2b4858ce85372bbf029ea61e28d176ab` (no `ca0d20f`), clonado en Lenovo, hoy en `F:\voicebox-apk-egress\voicebox-cluster` (3409 archivos checkout) |
| Cuota desintel en vivo | 🟢 | GPU **29,91/30 h** restantes (usadas 0,09), TPU 20/20, refresh 2026-12-12T00:00Z |
| Pull kernel original | 🟡 | Ver abajo: hoy es stub de paro |
| Push generador nuevo | 🟠 | 6 GPU + 1 CPU pusheados (13:17–13:42 MST), **los 7 QUEUED a las 14:00 MST**, sin URL túnel; vigilante activo en Lenovo F: |
| Registro estable | 🔵 | `https://voicebox.inea.mx` vivo (REGISTRO-ESTABLE.md); al salir la URL se registra desde Lenovo + heartbeat 5 min en F: |

## 1) Egress / repo Cluster (resumen Voicebox/F5, solo texto plano)

- Kernel F5 real en repo: `kernels\cloud_workers\kaggle-omni-voicebox-server\kaggle-omni-voicebox-server-f5-tts-real.py`
  (38.068 B) + `kernel-metadata.json`. Modelo español
  **`jpgallegoar/F5-Spanish`** (218 h, ckpt `model_1250000.safetensors` /
  `model_1200000.safetensors` / `model_last.pt` + `vocab.txt` vía
  `hf_hub_download`), fallback global F5-TTS. Env (solo nombres):
  `F5_MODEL_SOURCE`, `F5_HF_REPO_ES`, `F5_HF_REPO_GLOBAL`. Instala
  `git+https://github.com/jpgallegoar/Spanish-F5.git`, fastapi, uvicorn,
  pycloudflared, huggingface_hub.
  Rutas: `GET /`, `/health`, `/health/filesystem`, `/profiles`,
  `/profiles/{id}`, `/profiles/{id}/samples`, `/samples/{id}`,
  `/audio/{id}`, `POST /generate`, `GET /history`,
  `POST /v1/voicebox/generate`, `GET /v1/voicebox/config`,
  `/settings/captures|generation`, `/capture/readiness`, `/mcp/bindings`,
  `/tasks/active`, `POST /watchdog/disable`.
- Kernel anterior: `kernels\voicebox_server\voicebox_worker.py` (16.347 B),
  F5-TTS base SWivid desde HF o dataset Kaggle montado.
- Bridge local **:17493**: `services\voicebox_official_bridge.py` (104.990 B,
  modelo `jpgallegoar/F5-Spanish`, protocolos REST `/v1/*`, JSON-RPC, XML-RPC,
  gRPC-Web, MCP `/mcp`, GraphQL, WS, SSE, webhooks HMAC, A2A) +
  `services\voicebox_external_api_router.py`, `core\voicebox_engine.py`,
  `core\voicebox_api_keys.py`, `web_platform\routers\voicebox_router.py`.
- Voces: `storage\voicebox_presets\` **42 presets** (json+wav): alejavirivera,
  alex_peru_studio, alonso_latam_studio, alvaro_felipe_es,
  beatrice_mautino_it, bibi_bailas_pt, bilingirl_chika_ja, camila_peru_studio,
  catalina_chile_studio, cleo_abram_en, dalia_mexico_studio, daria_scione_ru,
  diana_uribe_es, dotcsv, edteam, elena_argentina_studio,
  gentleman_programming, gonzalo_colombia_studio, jefillysh, johanna_de,
  jorge_mexico_studio, lingüirosa_es (linguriosa_es), liziqi_zh,
  locutor_qa_certifier, lorenzo_chile_studio, mai_thi_de, midudev, nate_gentile,
  nunca_vi_cientista_pt, paloma_latam_studio, paola_venezuela_studio,
  rodrigo_tech_master, salome_colombia_studio, scilabus_fr,
  sebastian_venezuela_studio, shiyin_zh, simone_giertz_en, solange_fr, ter_es,
  tomas_argentina_studio, vanessa_hill_en, yuka_kinoshita_ja.
- Externos vendorizados: `external_repos\F5-TTS`, `Matcha-TTS`, `MeloTTS`,
  `voicebox-pytorch`.
- No se copió el repo a esta VM (grande, con wavs); queda en Lenovo F:.

## 2) Kaggle desintel (vía Lenovo, token solo env transitoria)

- Credenciales: `~/.kaggle/testing-accounts.json` transferido por mesh scp a
  Lenovo, hoy en `F:\voicebox-apk-egress\testing-accounts.json` (1339 B, ACL
  restringida a Usuario). Runner `F:\voicebox-apk-egress\voicebox-kaggle-run.py`
  (copia local en `recuperado/kaggle_run_lenovo.py`) pasa el token del índice 0
  solo como `KAGGLE_API_TOKEN` transitoria; `KAGGLE_CONFIG_DIR` en F:.
- `quota` desintel 🟢: GPU 29,91/30 h, TPU 20/20, refresh 2026-12-12T00:00Z.
- `kernels list --mine`: **no existe `desintel/voicebox-server`**; voicebox
  reales: `desintel/kaggle-omni-voicebox-server-f5-tts-real` (2026-11-07),
  `desintel/voicebox-worker-07654f24`, `desintel/omni-worker-voicebox-descargaintelectual`.
- Pull exacto `desintel/kaggle-omni-voicebox-server-f5-tts-real` a
  `F:\voicebox-apk-egress\kernel-desintel\`: 🟡 **la versión vigente en Kaggle
  es un stub de paro** (`kaggle-omni-voicebox-server-f5-tts-real.py`, 158 B,
  "Auto-generated Stop Script to save Kaggle GPU quota", `enable_gpu:false`,
  `enable_internet:false`, id_no 133309485). El código real F5 es el del repo
  Cluster (arriba). Sin secretos en el pull.
- Dataset `desintel/voicebox-web-assets`: 🟢 existe, contiene
  `presets/<voz>.json|.wav|_ref.wav` (p. ej. alejavirivera, beatrice_mautino_it,
  bibi_bailas_pt, bilingirl_chika_ja, cleo_abram_en, daria_scione_ru,
  diana_uribe_es; lista paginada). Es la fuente de muestras/presets.
- Hueco: `desintel/kmap-gateway-qwen2-5-0-5b` QUEUED, resto COMPLETE;
  cuota casi intacta.

## 3) Re-lanzamiento generador

- Kernel: `~/workspace/voicebox-apk/servicio/kernel/`
  (`desintel/voicebox-apk-server`, Chatterbox principal + F5
  jpgallegoar/F5-Spanish fallback, server embebido, túnel trycloudflare,
  phone-home opcional por secreto Kaggle `VOICEBOX_REGISTRY_URL/TOKEN` —
  sin token incrustado). sha256 local `voicebox_kernel.py` =
  `5ea2885e2339f82f49390eff1d44185955f53e61889db61a6702dab9efa392fe`
  (en Lenovo `ac12280c…` por CRLF de scp), py_compile OK, sin secretos en código.
- GitHub-antes-de-lanzar: 🟡 no aplicado — egress de esta VM muerto y el repo
  local `voicebox-apk` no tiene remote configurado (`servicio/` sin commitear,
  bundle local `voicebox-apk.bundle` presente). Se pusheó igual por orden
  13:11 con código local + hashes documentados.
- Push bajo lock: `orch.py run kaggle-testing --agent voicebox-egress-malla`
  (fence 7) → **"Kernel version 1 successfully pushed"**
  https://www.kaggle.com/code/desintel/voicebox-apk-server (13:17 MST).
- Estado: **QUEUED** desde 13:17 MST, aún sin `VOICEBOX_URL`.
- Vías paralelas por cola >5 min (mismo kernel, lock kaggle-testing cada vez,
  cuota GPU verificada en vivo antes de cada push):
  - `desintel/voicebox-apk-server` v1 13:17 MST, GPU 29,91/30, fence 7
  - `descargaintelectual/voicebox-apk-server` v1 13:24 MST, GPU 30/30, fence 8
  - `felipeoctavi0/voicebox-apk-server` v1 13:26 MST, GPU 30/30, fence 9
  - `eduardolicatero/voicebox-apk-server` v1 13:34 MST, GPU 30/30, fence 10
  - `miguelmartinez119/voicebox-apk-server` v1 13:35 MST, GPU 30/30, fence 11
  - `pabloalboreda/voicebox-apk-server` v1 13:36 MST, GPU 30/30, fence 12
- **Status 13:36 MST: los 6 GPU QUEUED, ninguno RUNNING, sin URL túnel**
  (cola GPU global Kaggle; `kmap-gateway-qwen2-5-0-5b` también QUEUED).
- Respaldo CPU: `descargaintelectual/voicebox-apk-server-cpu` v1 pusheado
  13:42 MST (lock kaggle-testing fence 13, `enable_gpu:false`, backend
  F5-Spanish `VOICEBOX_BACKEND=f5`, sha256 local
  `130717b9a39161cea4145ba44cf6ace9490d4f66e37a8f580f2c49d6c53fc802`).
- **Status 13:45 MST: 7 kernels QUEUED** (6 GPU + 1 CPU), ninguno RUNNING,
  sin URL. Vigilante relanzado 13:45 con timeout 45 s + kill de árbol por
  llamada Kaggle y el kernel CPU incluido en la lista (el primer vigilante
  se atoró en una llamada CLI lenta y fue reemplazado).
- **Status 13:53 MST: 7 kernels QUEUED** (verificado directo y por vigilante).
  Cola GPU desintel desde 13:17 MST (>35 min) y CPU desde 13:42: cola global
  Kaggle no cede. Vigilante vivo en Lenovo vía WMI (pid 24372, los lanzamientos
  detached por SSH morían con la sesión), ciclo completo cada 3 min en
  `F:\voicebox-apk-egress\vigilante.log`; al primer RUNNING registra URL +
  heartbeat. Tarea programada `VoiceboxVigilante` creada como respaldo
  (detenida, el proceso WMI es el activo).
- Vigilante lanzado en Lenovo 13:37 MST: `F:\voicebox-apk-egress\vigilante.py`
  (copia en `recuperado/vigilante_lenovo.py`, log `F:\voicebox-apk-egress\vigilante.log`):
  poll status de los 6 cada 3 min; primer RUNNING → busca `VOICEBOX_URL`
  trycloudflare en `kernels output`, registra en `voicebox.inea.mx/registro`
  (token solo leído de `F:\voicebox-registro\secrets\registry-token`) y
  heartbeat/re-registro + health cada 5 min. El primero que arranque manda:
  registrar URL, health 200, E2E `probar_servicio.py` con
  `muestras/mi_voz_ref.wav`, catálogo 42 con presets
  `storage/voicebox_presets/` del repo en F: (42 JSON + 121 WAV) vía
  `generar-audios-catalogo.py` → `audios/`.
  Al arrancar: obtener URL del output/log, registrarla desde Lenovo
  (`POST https://voicebox.inea.mx/registro`, token solo leído de
  `F:\voicebox-registro\secrets\registry-token`, script
  `recuperado/registrar_heartbeat_lenovo.py` → F:, heartbeat/re-registro
  cada 5 min), verificar `https://voicebox.inea.mx/health` 200 y correr
  `servicio/probar_servicio.py` a `muestras/`.

## Bloqueos exactos

- HP One: timeout 60 s proxy EOF (inaccesible por malla hoy).
- Cola GPU Kaggle desintel: kernel QUEUED pese a cuota 29,91 h; si no arranca,
  vía alterna = otra cuenta con cuota (descargaintelectual/felipeoctavi0/
  eduardolicatero/miguelmartinez119/pabloalboreda, 30 h c/u según coordinador)
  con metadata id ajustado, o ThinkPad como egress.

## Cierre 14:02 MST

- Pull traído a `recuperado/kernel-desintel/` (stub 158 B + metadata 638 B,
  chmod 600, sin secretos).
- Último ciclo vigilante 14:00 MST: 7/7 QUEUED. Sin URL que registrar todavía;
  `https://voicebox.inea.mx/health` queda pendiente del primer RUNNING
  (el vigilante registra + heartbeat solo al detectar URL).
- Pendiente al arrancar el primero: health 200 en voicebox.inea.mx, E2E
  `probar_servicio.py` con `muestras/mi_voz_ref.wav`, catálogo 42 audios con
  presets de F: vía `generar-audios-catalogo.py`.
