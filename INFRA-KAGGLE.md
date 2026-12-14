# VOICEBOX-APK — INFRA Kaggle / GitHub / túnel

Fecha: 2026-12-11 ~13:03 MST (20:03 UTC). Solo lectura/verificación. No se empujó nada, no se paró nada, no se tocó ASUS, ningún secreto impreso.

## Semáforo

| Tema | Estado | Medida |
|---|---|---|
| Egress VM → Kaggle/GitHub | 🔴 | `quota` 7/7 cuentas timeout 60 s (rc=124); `curl` kaggle.com, github.com y api Kaggle timeout 20 s (rc=124); `git ls-remote` Cluster timeout 45 s; `gh auth status` timeout 30 s. Es el egress/proxy de esta VM, no las cuentas. |
| Cuota/huecos en vivo hoy | 🟠 | No medible hoy por el egress. Última medición viva: 2026-11-29 (`docs/KAGGLE_FLEET.md`). Re-medir antes de cualquier push. |
| Lock orquestador | 🟢 | `kaggle-testing` FREE y `kaggle-main` FREE (status --json hoy). |
| GitHub local | 🟡 | `gh` 2.102.0 + `~/.config/gh/hosts.yml` presente + credential helper git presente; sin verificación en vivo por egress. |
| Código Voicebox/F5 en monorepo | 🟡 | No está. Solo menciones en `docs/KAGGLE_FLEET.md`. |
| Pull `desintel/voicebox-server` | 🔴 | Intentado, timeout 50 s (rc=124). Carpeta destino creada y vacía. Reintentar al volver el egress. |
| Patrón túnel gateway | 🟢 | Localizado y documentado abajo (kernel 56). |

## 1) Cuentas Kaggle — script, cuota, huecos

- Script: `~/workspace/kaggle-models-monorepo/ops/kaggle-lab/kaggle_lab.py`
  - Uso: `python3 ops/kaggle-lab/kaggle_lab.py <índice 0-6> <args de kaggle...>` (desde el monorepo). Ej.: `... 0 quota`, `... 0 kernels list --mine`.
  - Lee el token de `~/.kaggle/testing-accounts.json` (chmod 600 verificado) y lo pasa solo como env transitoria `KAGGLE_API_TOKEN`; nunca lo imprime; limpia `KAGGLE_USERNAME`/`KAGGLE_KEY`.
  - Binario: `~/.venv-kaggle/bin/kaggle` — Kaggle CLI 2.2.5 (el `kaggle` de PATH no existe).
  - Push (no usado aquí): `ops/kaggle-lab/kaggle_lab_push.py <índice> <kernel-src-dir>`.
- Índices: 0 `desintel` · 1 `descargaintelectual` · 2 `felipeoctavi0` · 3 `eduardolicatero` · 4 `miguelmartinez119` · 5 `pabloalboreda` · 6 `descargaintelectual7`.
- Principal: credencial local SÍ — `~/.kaggle/kaggle.json` (chmod 600), username `fernandocarrerar` (valor no leído/impreso). Se usa con el binario directo: `~/.venv-kaggle/bin/kaggle quota`.

### Cuota/huecos: hoy no medible 🔴 + última medición viva 2026-11-29

Hoy (2026-12-11 ~12:55–13:02 MST): `quota` en índices 0–6, todos timeout 60 s sin salida. `kernels list/status` no se intentaron tras eso (misma ruta de red; cada intento quema 60 s). No hay dato en vivo de sesiones GPU corriendo hoy.

Última medición viva (`docs/KAGGLE_FLEET.md`, 2026-11-29 08:42–08:47 MST; refresh de cuota entonces: 2026-12-05T00:00Z; la cuota GPU ~30 h/semana refresca sábado 00:00 UTC, o sea que desde entonces hubo al menos un refresh):

| Índice | Cuenta | GPU restante (29 nov) | RUNNING / QUEUED (29 nov) | Huecos (29 nov) |
|---|---|---|---|---|
| 0 | desintel | 29,78 h | 1 CPU / 0 | CPU ~4, **GPU ~2** |
| 1 | descargaintelectual | 29,74 h | 2 CPU / 0 | CPU ~3, **GPU ~2** |
| 2 | felipeoctavi0 | 30,00 h | 1 / 2 GPU | GPU ef. 0 |
| 3 | eduardolicatero | 29,99 h | 1 / 1 | GPU ~1 |
| 4 | miguelmartinez119 | 26,02 h | 2 (56-cpu + 56 GPU) / 0 | GPU ~1 |
| 5 | pabloalboreda | 24,16 h | 2 / 1 | GPU 0 |
| 6 | descargaintelectual7 | 24,15 h | 1 / 1 | GPU 0 |
| principal | fernandocarrerar | 29,96 h | 2 CPU RUNNING, 2 GPU QUEUED | CPU ~3, GPU ef. ~0 |

Límites duros (skill kaggle-lab): sesión máx. 12 h, ~30 h GPU/semana, 20 h TPU/semana, 2 sesiones GPU simultáneas (5 CPU), 2×T4 16 GB, sin IP pública/inbound. Nunca borrar kernels.

### Cuenta recomendada para Voicebox

🟢 **Índice 0 `desintel`** — es donde `voicebox-server` F5-TTS ya corrió COMPLETE (7 nov), históricamente 2 huecos GPU y cuota casi intacta. Respaldo: índice 1 `descargaintelectual` (2 huecos GPU el 29 nov; su voicebox-server quedó CANCELLED el 24 sep).
🟠 Condición: al volver el egress, re-medir `quota` + `kernels list --mine` de 0 y 1 y confirmar hueco GPU libre antes de empujar (regla de la skill). No empujar a ciegas con el dato del 29 nov.

## 2) Lock del orquestador — comandos exactos

Mecanismo: `~/workspace/kaggle-models-monorepo/ops/orchestrator/orch.py`. Áreas: `repo-git, kaggle-main, kaggle-testing, omniroute-live, openclaw-live, mail-masks, ainative, audit`. Hoy: `kaggle-testing` FREE, `kaggle-main` FREE.

```bash
cd ~/workspace/kaggle-models-monorepo
# estado
python3 ops/orchestrator/orch.py status --json
# adquirir (antes de cualquier push a cuenta testing)
python3 ops/orchestrator/orch.py lock kaggle-testing --agent <tu-agente> [--ttl <seg>] [--hold <seg>]
# forma preferida: ejecutar el push DENTRO del lock (adquiere, corre, libera)
python3 ops/orchestrator/orch.py run kaggle-testing --agent <tu-agente> [--timeout <seg>] -- <comando push>
# liberar (siempre, incluso si el push falla)
python3 ops/orchestrator/orch.py unlock kaggle-testing --agent <tu-agente> [--fence <fence>]
```

Notas: `--fence` en unlock debe coincidir con el fence vigente (con fence viejo se rechaza); `--force` solo si el lock está stale/expirado. Para la principal el área es `kaggle-main`. Nunca dos pushes simultáneos a la misma cuenta. (Sintaxis de `run` con `--` verificada en el código de `orch.py`: todo lo que va tras el primer `--` es el comando.)

## 3) GitHub

- 🟡 `gh` 2.102.0 instalado; `~/.config/gh/hosts.yml` existe; git tiene credential helper para github.com/gist.github.com (valores no leídos). Identidad git global: user.name/email presentes.
- 🔴 Verificación en vivo imposible hoy: `gh auth status` timeout 30 s, `git ls-remote https://github.com/PabloArboledai/Kaggle-Omni-AI-Cluster.git HEAD` timeout 45 s (rc=124, sin salida), `curl https://github.com/` timeout 20 s. No se puede afirmar ni negar acceso al repo Cluster hasta que vuelva el egress; la config local sugiere que la auth existe.
- Monorepo local: `~/workspace/kaggle-models-monorepo`, origin `https://github.com/PabloArboledai/kaggle-models-monorepo.git`, rama actual `driver-t`.

## 4) Voicebox/F5 en el monorepo + recuperación del kernel original

- Grep acotado (`repos/voice-image`, `repos/gateway`, `docs/KAGGLE_FLEET.md`, `ops`, `scripts`): **no hay código Voicebox/F5 en el repo**. Solo menciones en `docs/KAGGLE_FLEET.md`:
  - `voicebox-server` F5-TTS COMPLETE 7 nov en `desintel`; CANCEL_ACKNOWLEDGED en `descargaintelectual` (24 sep) y `pabloalboreda` (7 nov); voicebox workers COMPLETE en desintel (sep) y pabloalboreda (7 nov). Su código NO está en el repo.
  - Kernels de voz que sí están: `repos/voice-image/12-whisper-small`, `77-agent-voice2`, `82-agent-multimodal`, `11-sdxl-inference`, `22-agent-image-text`, `63-agent-image-caption`, `83-agent-videosum`.
- 🔴 Pull intentado hoy: `python3 ops/kaggle-lab/kaggle_lab.py 0 kernels pull desintel/voicebox-server -p ~/workspace/voicebox-apk/recuperado/kernel-desintel -m` → timeout 50 s (rc=124), carpeta vacía. Arquitectura/API/modelo del kernel original: **pendiente hasta recuperar el código**; no se inventa.
- Al volver el egress, secuencia de recuperación:
  1. `python3 ops/kaggle-lab/kaggle_lab.py <i> kernels list --mine` para i=0,1,5 y filtrar `voicebox*` (confirmar refs exactas).
  2. Pull de `desintel/voicebox-server` a `~/workspace/voicebox-apk/recuperado/kernel-desintel/` (comando de arriba).
  3. Revisar si contiene secretos: reportar solo nombres de variables; cualquier archivo con valores en claro queda chmod 600 y fuera de informes/repo.

## 5) Patrón túnel gateway (cómo levantan trycloudflare y registran URL)

Kernels patrón en el monorepo (`repos/gateway/`): `56-omniroute-gateway` (GPU), `56-omniroute-gateway-cpu`, `85-agent-omniroute-v2` / `-cpu` / `-bun`, `95-agent-openclaw` (+`-cpu`/`-bun`), `96-agent-mail-masks-cpu` (+a/b), `97-agent-mail-sender-cpu`. Bootstrap reutilizable: `ops/kaggle-kernel-bootstrap.py` (instala cloudflared pin 2026.11.2 en `/kaggle/working/bin/`).

Patrón del 56 (notebook `repos/gateway/56-omniroute-gateway/56-omniroute-gateway.ipynb`):

1. Servicio local en `127.0.0.1:8000` (FastAPI/uvicorn).
2. Descarga `cloudflared-linux-amd64` del release de GitHub a `/tmp/cloudflared`, chmod 755, verifica binario válido.
3. Dos modos:
   - **Nombrado** (subdominio estable): si existe secreto Kaggle `CLOUDFLARE_TUNNEL_TOKEN` → `cloudflared tunnel run --token <token>`, espera `Registered tunnel connection` en `/tmp/cloudflared.log` (hasta 120 s), `PUBLIC_URL = https://<CLOUDFLARE_HOSTNAME>` (default `omniroute.inea.mx`).
   - **Rápido** (sin token): `cloudflared tunnel --url http://127.0.0.1:8000`, parsea `https://[\w-]+\.trycloudflare\.com` de la salida del proceso → `PUBLIC_URL`.
4. Registro de la URL:
   - 56 GPU: imprime la URL y la instrucción de registro manual `POST /api/provider-nodes` con `baseUrl = PUBLIC_URL + /v1` en OmniRoute; escribe `info = {public_url, tunnel_mode}`.
   - 56 CPU (más completo, copiar este): phone-home automático `POST https://omniroute.inea.mx/api/k56cpu-report` con `{public_url, gateway_api_key, public_url_verified}`; verifica la URL contra `/health` antes de reportar; fallbacks de túnel en orden pinggy → localhostrun → serveo → bore → trycloudflare; en el keep-alive adopta URLs tardías que verifiquen.
5. Keep-alive: bucle heartbeat cada 60 s hasta ~11 h que mantiene vivos uvicorn + cloudflared y loguea `health / cloudflared vivo|MUERTO / url`. Sin ese bucle, el kernel termina y el túnel muere.
6. Secretos del patrón (solo nombres): `CLOUDFLARE_TUNNEL_TOKEN`, `CLOUDFLARE_HOSTNAME`, `GATEWAY_API_KEY`, `OMNIROUTE_API_KEY` (lista en `ops/kaggle-kernel-bootstrap.py`).

Para Voicebox: mismo esqueleto — FastAPI F5-TTS en `127.0.0.1:<puerto>`, cloudflared rápido (o nombrado si hay token), parseo trycloudflare, phone-home de la URL a un receptor conocido + verificación `/health`, keep-alive 11 h. Ojo: trycloudflare da URL efímera distinta en cada arranque; la APK necesita o túnel nombrado con subdominio estable o descubrir la URL vía el receptor del phone-home.

## Pendientes al volver el egress (en orden)

1. 🟠 Re-medir `quota` + `kernels list --mine` índices 0 y 1 (y principal) — confirmar hueco GPU + cuota de hoy.
2. 🟠 Pull `desintel/voicebox-server` + lista `voicebox*` en 0/1/5; resumir arquitectura/API/modelo; secretos solo por nombre, chmod 600 si aparecen valores.
3. 🟠 `gh auth status` + `git ls-remote` de `PabloArboledai/Kaggle-Omni-AI-Cluster` para cerrar el 🟡 de GitHub.
