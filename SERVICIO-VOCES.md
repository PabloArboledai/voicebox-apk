# SERVICIO DE VOCES VOICEBOX — estado 2026-12-11 ~13:05 MST (coordinador C)

## Semáforo
| Pieza | Estado | Medida |
|---|---|---|
| Modelo principal | 🟢 decidido | Chatterbox Multilingual V3 (`chatterbox-tts==0.1.7`, MIT, es + es-mx-latam, ref 5–10 s sin transcript), install `--no-deps` plan A / pin torch plan B. Ver `MODELO-TTS.md` |
| Fallback/continuidad | 🟢 en código | F5-TTS + `jpgallegoar/F5-Spanish` (Voicebox original), `engine:"f5"`, fallback automático si el principal falla |
| API FastAPI | 🟢 código listo | `servicio/server.py`: `/health /voices POST /voices POST /tts /jobs/{id} /audio/{id}.wav`, cola serial GPU, CORS, Bearer opcional `VOICEBOX_API_KEY`, troceo ≤200 chars |
| Kernel Kaggle | 🟢 paquete listo | `servicio/kernel/` (`desintel/voicebox-apk-server`, GPU+internet, privado): pip, API, túnel trycloudflare, phone-home, auto-sleep idle 90 min, keepalive |
| Egress VM → Kaggle/GitHub | 🔴 | timeouts 20–60 s verificados 12:55–13:04 MST (quota 7/7, curl, git ls-remote). Cuota hoy NO verificada; última viva 2026-11-29: desintel 29,78 h GPU, ~2 huecos |
| Pull kernel original | 🔴→🔵 | `desintel/voicebox-server` pull timeout desde VM; reintentando vía malla HP One/Lenovo (sin ASUS/AWS) |
| Registro estable | 🟢 VIVO 13:12 MST | https://voicebox.inea.mx Worker voicebox-registro + Durable Object, proxy al túnel registrado, verificado desde Lenovo (REGISTRO-ESTABLE.md) |
| Servicio vivo + muestras | 🟠 | Pendiente de egress/malla para push a Kaggle; cliente E2E listo `servicio/probar_servicio.py` |

## URL pública
- Estable 🟢 (default APK): `https://voicebox.inea.mx` — `GET /registro` estado, proxy a `/health /tts ...`
- Dominio original `voicebox.civer.cloud`: en verificación vía malla (DOMINIO-CIVER-CLOUD.md)
- Túnel de la sesión Kaggle: `https://<aleatorio>.trycloudflare.com`
  (cambia por sesión; el kernel la registra por phone-home en
  `VOICEBOX_REGISTRY_URL` con Bearer `VOICEBOX_REGISTRY_TOKEN`, secretos
  Kaggle/bóveda, nunca en código).

## Re-lanzar / mantener vivo
1. Verificar cuota+hueco y lock: `orch.py run kaggle-testing --agent voicebox-c -- <push>`
   (ver `INFRA-KAGGLE.md` §2). Cuenta: desintel (0), respaldo descargaintelectual (1).
2. GitHub antes de lanzar: commit+push de `servicio/` con recibo ls-remote.
3. Push: `python3 ops/kaggle-lab/kaggle_lab.py 0 kernels push -p ~/workspace/voicebox-apk/servicio/kernel`
   (o `kaggle_lab_push.py`). Nunca parar kernels ajenos; sesión máx. 12 h,
   ~30 h GPU/semana/cuenta, auto-sleep a los 90 min sin uso para no quemar cuota.
4. Al arrancar imprime `VOICEBOX_URL=...` y hace phone-home; verificar
   `curl <url>/health` y correr `probar_servicio.py <url> muestras/`.

## Evidencia pendiente
Voz normal + clonada generadas en vivo con tiempos: `muestras/evidencia.json`
al primer kernel que responda. Cifras de calidad del Voicebox original
(cinema_320/EBU R128/40–42 voces) = auditoría previa, no verificadas aún.

## Actualización 13:45 MST
- 7 kernels pusheados bajo lock kaggle-testing, todos QUEUED (cola Kaggle):
  GPU `voicebox-apk-server` en desintel 13:17, descargaintelectual 13:24,
  felipeoctavi0 13:26, eduardolicatero 13:34, miguelmartinez119 13:35,
  pabloalboreda 13:36; CPU respaldo descargaintelectual/voicebox-apk-server-cpu
  13:42 (F5-Spanish). Cuotas verificadas: desintel 29,91/30 h, resto 30/30.
- Vigilante en Lenovo F:\voicebox-apk-egress\vigilante.py (poll 3 min):
  primer RUNNING → registra URL en voicebox.inea.mx + heartbeat 5 min.
- Kernel original pull: la versión vigente en Kaggle es stub de paro 158 B;
  código real F5 en repo Cluster (Lenovo F:, master 708d36a) con 42 presets.
- voicebox.civer.cloud: 🔴 530/1033 túnel ASUS muerto; ningún token puede
  borrar su DNS (403/10000) ni atar custom domain (409/100117). Script de
  activación listo en dominio-civer/; alternativa inea.mx 🟢 200.
- Muestras/audios 42: pendientes del primer kernel RUNNING (presets listos,
  generador listo). Sin audio generado aún: no se inventa evidencia.
