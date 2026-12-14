# Registro estable VoiceBox — phone-home kernel Kaggle → voicebox.inea.mx

🟢 **Funcionando en vivo** (verificado 2026-12-11 ~13:12 MST desde Lenovo).
La APK usa como default `https://voicebox.inea.mx` y ya no depende de la
URL cambiante del túnel trycloudflare de cada sesión Kaggle: el Worker
proxea al túnel registrado.

## Arquitectura

```
kernel Kaggle (FastAPI TTS + cloudflared trycloudflare)
   │  POST /registro  {"url":"https://…trycloudflare.com"}  (Bearer, cada 5 min)
   ▼
Worker Cloudflare `voicebox-registro`  ←  https://voicebox.inea.mx (custom domain)
   │  guarda {url, updated_at} en Durable Object SQLite
   │  proxea todo lo demás (/health, /tts, …) al origen registrado
   ▼
APK / usuario → https://voicebox.inea.mx
```

- KV no se usó porque los tokens Cloudflare disponibles no tienen permiso
  KV: `POST/GET /accounts/{cuenta}/storage/kv/namespaces` → `401`, código
  `10000 Authentication error`, con `wrangler-token` y con `dns-edit-token`
  (probado 2026-12-11 desde Lenovo). El Durable Object SQLite cumple lo
  mismo con consistencia fuerte.
- Código: `registro/worker.js`, `registro/deploy.py`, `registro/probar.py`,
  `registro/README.md` (con reversión). Despliegue ejecutado desde Lenovo
  por malla (egress de esta VM muerto), tokens Cloudflare por ruta.
- DNS anterior de `voicebox.inea.mx`: ninguno (respaldo `[]`). Tras el
  despliegue: AAAA `100::` proxied (custom domain de Cloudflare).
  Ningún otro subdominio tocado; `control-remoto.inea.mx` sigue atado a
  `volume-control-proxy` (verificado por API; su `/api/health` dio 530 en
  la prueba, origen de ese frente caído, ajeno a este cambio: su DNS y
  binding están intactos).

## Discos (regla Rubén 2026-12-11 13:07 MST)

Runtime 100% Cloudflare, cero Lenovo. En Lenovo solo quedan scripts,
respaldo DNS y el token de escritura, en **F: MEDIA-1TB** (931,5 GB,
761,8 GB libres medidos ~13:12 MST): `F:\voicebox-registro\`.
Nada nuestro en C: (SISTEMA, 6,7 GB libres; lo que se creó ahí al
desplegar se movió a F: y se borró de C:, verificado) y nada en el 2TB
de Mercado Libre (I: SSD 1953,1 GB, prohibido). Los tokens Cloudflare
preexistentes de otros frentes se leyeron por ruta, sin moverlos.

## Endpoints

| Método | Ruta | Auth | Respuesta |
|---|---|---|---|
| GET | `https://voicebox.inea.mx/registro` | pública | `{ok,url,updated_at,age_seconds,stale,test}`; `url:null` sin kernel |
| POST | `https://voicebox.inea.mx/registro` | `Authorization: Bearer <token>` | registra `{"url":"https://…","test":false}` |
| DELETE | `https://voicebox.inea.mx/registro` | Bearer | limpia el registro |
| GET | `https://voicebox.inea.mx/registro/health` | pública | `{ok,service,registered,updated_at}` |
| * | `https://voicebox.inea.mx/<ruta del servicio>` | — | proxy al túnel registrado; `503` JSON si no hay registro, `502` si el origen no responde |

Validación de escritura: solo `https`, nunca el propio `voicebox.inea.mx`
(anti-loop). `stale:true` si el último phone-home supera 15 min.

## Phone-home del kernel (coordinador del servicio)

Variables del kernel:

- `VOICEBOX_REGISTRY_URL=https://voicebox.inea.mx/registro`
- `VOICEBOX_REGISTRY_TOKEN` = secreto de Kaggle con el token de escritura.
  El valor vive solo en Lenovo en
  `F:\voicebox-registro\secrets\registry-token` (ACL Usuario+SYSTEM);
  quien configure el secreto de Kaggle lo lee de ahí por malla. Nunca en
  repo, chat ni informes.

Al levantar el túnel y cada 5 min (heartbeat, sesión máx. 12 h):

```python
import os, threading, time, urllib.request, json

def phone_home(tunnel_url):
    def loop():
        while True:
            try:
                req = urllib.request.Request(
                    os.environ.get("VOICEBOX_REGISTRY_URL",
                                   "https://voicebox.inea.mx/registro"),
                    method="POST",
                    headers={"Authorization": "Bearer " + os.environ["VOICEBOX_REGISTRY_TOKEN"],
                             "Content-Type": "application/json"},
                    data=json.dumps({"url": tunnel_url}).encode())
                urllib.request.urlopen(req, timeout=15).read()
            except Exception as e:
                print("phone-home fallo:", e)
            time.sleep(300)
    threading.Thread(target=loop, daemon=True).start()
```

La APK no necesita cambios: default `https://voicebox.inea.mx`; si quiere
mostrar estado, `GET /registro` dice URL vigente, antigüedad y `stale`.

## Verificación en vivo (2026-12-11, desde Lenovo, `registro/probar.py`)

| Prueba | Resultado |
|---|---|
| `GET /registro/health` | 200 `{ok:true,registered:false}` |
| `GET /registro` inicial | 200 `url:null` |
| `POST /registro` sin auth | 401 (esperado) |
| `POST /registro` con auth `https://example.com` `test:true` | 200, `updated_at` 20:12:12Z |
| `GET /registro` | 200 devuelve `https://example.com`, `age_seconds:0`, `stale:false` |
| `GET /` (proxy) | 200, cuerpo Example Domain, header `X-Voicebox-Origen: https://example.com` |
| `GET /health` (proxy) | 404 de example.com con header de origen (prueba el proxy) |
| `DELETE /registro` + `GET /registro` | 200, registro limpio `url:null` |
| `GET /health` sin registro | 503 JSON explicativo (esperado) |
| Regresión `control-remoto.inea.mx` | binding/DNS intactos por API; su origen dio 530 (frente ajeno) |

Registro final: **limpio** (`url:null`), listo para el primer kernel real.

## Reversión

Ver `registro/README.md`: borrar el custom domain
(`a5d9df70ea607d86d428034c9d8676408e8ddd03`) y el Worker
`voicebox-registro`; el DNS vuelve a no existir, como antes. Opcional
borrar `F:\voicebox-registro\` en Lenovo.

## Semáforo

- 🟢 Worker + dominio + proxy + auth + limpieza: verificado en vivo.
- 🟠 Pendiente de otros frentes: meter `VOICEBOX_REGISTRY_TOKEN` como
  secreto de Kaggle y llamar `phone_home()` en el kernel; primer registro
  real con URL trycloudflare.
- 🟡 `control-remoto.inea.mx/api/health` 530 observado (origen de volumen
  caído; no causado por este cambio, binding intacto).
