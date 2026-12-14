# Phone-home VoiceBox I2 — el próximo server se registra solo (2026-12-11 18:52–19:05 MST)

## Diagnóstico (H, confirmado)
`voicebox.inea.mx` Worker vivo, `GET /registro` 200 `url:null`, `/health` 503.
`POST /registro` exige Bearer; el secreto Kaggle `VOICEBOX_REGISTRY_TOKEN`
no está seteado en ninguna cuenta → un kernel sin token que levante túnel
recibe 401 y el health sigue 503 aunque el servidor esté arriba. El token
vive solo en Lenovo `F:\voicebox-registro\secrets\registry-token`.

## Vías evaluadas
| Vía | Veredicto | Evidencia |
|---|---|---|
| (a) Secreto Kaggle por API/CLI | 🔴 No existe mecanismo | `kaggle --help` y `kaggle kernels --help` en Lenovo sin comando de secretos (verificado 18:56 MST); los User Secrets de Kaggle solo se crean en la UI (Add-ons), no hay endpoint público para setearlos por cuenta. |
| (b) Vigilante Lenovo registra con el token | 🟡 Respaldo, no primaria | El output de un kernel RUNNING llega vacío por API (miguelmartinez119-cpu RUNNING: `kernels output` rc=0, 0 archivos; al COMPLETE el túnel ya murió). Sin URL en curso, el vigilante no puede registrar un server vivo hoy. Queda refinado como respaldo por si Kaggle da log en curso. |
| (c) Registro público con validación trycloudflare+health | 🔴 Rechazada | Cualquiera puede levantar un trycloudflare con un `/health` falso y secuestrar el proxy de `voicebox.inea.mx` (la APK y los usuarios irían a un origen ajeno: phishing/MITM de audios y textos). La validación de health no prueba identidad. No se abre. |
| (d) **Token inyectado en kernel privado** (la que ya funcionó en 4) | 🟢 **Primaria, extendida a 14/14** | Placeholder en repo; el token se inyecta solo en Lenovo en copia efímera, se pushea como kernel `is_private=true`, la copia se borra y se verifica `existe=False`. El kernel registra al levantar el túnel y re-registra cada 240 s (heartbeat < stale 15 min). Riesgo acotado: token de bajo privilegio (solo registro), visible en el código privado de la cuenta dueña, rotable en el Worker. |

## Implementado
- 🟢 **14/14 kernels server con phone-home**: 4 previos (17:55–18:02 MST:
  descargaintelectual7 cpu+gpu, desintel cpu, eduardolicatero cpu) + **10
  pusheados hoy 18:59–19:01 MST bajo lock `kaggle-testing` fence 17**
  (desintel gpu v2, descargaintelectual cpu v2 + gpu v2, felipeoctavi0
  cpu v3 + gpu v2, eduardolicatero gpu v2, miguelmartinez119 cpu v2 +
  gpu v2, pabloalboreda cpu v3 + gpu v2). Todos rc=0, POST-status QUEUED,
  copias con token borradas (`existe=False` x10). Ningún kernel parado:
  el push salta cualquier RUNNING (guard en el script) y no había ninguno.
  Los 2 COMPLETE (descargaintelectual/miguel cpu) quedaron re-encolados
  con token: son justo las cuentas que ya demostraron arrancar en CPU.
  Plantillas: `servicio/phone-home-20261211/` (14 dirs, placeholder, sin
  token); `build_phone_home.py` genera las 14; push desde Lenovo con
  `push_phone_home_lenovo.py resto` (salta los 4 ya pusheados para no
  resetear su cola).
- 🟢 **Vigilante respaldo refinado** `registro/vigilante-registro-lenovo.py`
  → Lenovo `F:\voicebox-apk-egress\vigilante-registro.py`, vivo vía WMI
  PID 30412 desde 19:03 MST (los detached por SSH mueren con la sesión;
  WMI sobrevive, verificado en sesión nueva), poll 3 min de los 14.
  Corrige a `vigilante-alt.py` (detenido, PID 29168, archivo intacto =
  reversible): anti-flip por `GET /registro` fresco (el alt buscaba la URL
  en el cuerpo de `/health`, donde nunca viene), valida `/health` directo
  del candidato con identidad VoiceBox antes de registrar, heartbeat solo
  mientras candidato sano + kernel RUNNING (el alt re-registraba en bucle
  aunque el túnel muriera, tapando el stale), cobertura 14 vs 7.
  El `vigilante.py` original (PID 24372) no se tocó.
- 🟢 **Motívame automático** `motivame-auto.py`: poll 60 s a
  `/registro`+`/health`; con health 200 y registro real (no test) corre
  `motivame.py` una vez; sin health no genera nada (rc=2). Dry verificado
  19:03 MST: registro null/health 503 → rc=2 sin generar.

## Verificación sin server vivo (18:59–19:05 MST, desde Lenovo)
| Prueba | Resultado |
|---|---|
| Selftest vigilante: POST sin auth | 401 esperado |
| POST `https://example.com` `test:true` con token | 200, `updated_at` 01:59:34Z |
| GET /registro | url example.com, `test:true`, stale false |
| GET / (proxy) | 200 Example Domain |
| DELETE limpieza (solo si seguía siendo la de prueba) | 200, registro null |
| GET /health final | 503 JSON (sin registro, correcto) |
| `--once` dry vigilante | 14/14 QUEUED listados, sin registrar |
| Pushes resto x10 | rc=0, QUEUED post, copias borradas |
| Vigilante WMI | PID 30412, ciclo completo 19:03:30, vivo en sesión SSH nueva |
| motivame-auto `--una-vez` | rc=2, no genera sin health |

## Qué pasa cuando arranque el próximo server
1. El kernel levanta cloudflared, imprime `VOICEBOX_URL=…trycloudflare.com`
   y hace `registry(public)`: POST con Bearer (secreto Kaggle/env si
   existiera, si no el inyectado) x3 reintentos → `GET /registro` con URL
   fresca, `voicebox.inea.mx/health` pasa a 200 vía proxy.
2. Heartbeat cada 240 s mantiene `stale:false` toda la sesión (máx 12 h).
3. Respaldo: si el phone-home fallara pero la URL apareciera en output, el
   vigilante Lenovo la valida y registra él. Si otro server ya registró
   fresco, nadie lo pisa (anti-flip en vigilante; entre kernels gana el
   último heartbeat, todos son el mismo servicio).
4. `python3 motivame-auto.py` (o el vigilante H2) genera el audio fresco
   en cuanto health dé 200.

## Pendientes / riesgos
- 🟠 Cola Kaggle: 14/14 QUEUED a las 19:03 MST; el health 200 depende de
  que Kaggle ceda un slot (CPU ya arrancó 2 veces hoy y completó).
- 🟡 Re-push resetea la posición en cola de los 10 (aceptado: un server
  sin token que arranca no da health público; con token sí).
- 🟡 Token visible en código privado de 7 cuentas de testing; si se
  compromete, rotar en el Worker + re-push (script listo, ~2 min).
- Reversión: vigilante-alt sigue en F: (relanzar por WMI); los kernels
  vuelven a la versión anterior con un push de la plantilla sin phone-home
  (`servicio/kernel/`, `servicio/kernel-cpu/`); registro se limpia con
  DELETE Bearer.
