# voicebox.civer.cloud — re-despliegue fuera de ASUS

🟠 **Pendiente/bloqueado por permisos Cloudflare (no es falla del servicio)** —
medido 2026-12-11 13:19–13:22 MST desde Lenovo por malla. La ruta alternativa
🟢 `https://voicebox.inea.mx` responde HTTP 200 real (ver abajo). Se siguen
probando vías; este archivo se actualiza en el momento.

## Estado actual (evidencia curl desde Lenovo)

| URL | Resultado |
|---|---|
| `https://voicebox.civer.cloud/registro/health` | 🔴 HTTP **530**, `error code: 1033` (túnel sin conector vivo), `Server: cloudflare`, CF-RAY `a6872fb9cd8e2edf-LAX` 20:19:49 GMT |
| `https://voicebox.civer.cloud/health` | 🔴 HTTP 530 / 1033 (13:21 MST) |
| `https://civer.cloud/` | 🔴 HTTP 530 / 1033 (mismo túnel muerto, ajeno, no tocado) |
| `https://voicebox.inea.mx/registro/health` | 🟢 HTTP **200** `{"ok":true,"service":"voicebox-registro","registered":false,"updated_at":null}` |
| `https://voicebox.inea.mx/registro` | 🟢 HTTP **200** `{"ok":true,"url":null,...,"stale":true}` (kernel aún sin phone-home) |

DNS público: `voicebox.civer.cloud` resuelve a anycast Cloudflare
`104.21.94.237, 172.67.141.156` (proxied, registro externo tipo A/CNAME según
API, ver 100117 abajo). El túnel histórico (ASUS, prohibido) no tiene
conector vivo: 530/1033. En la cuenta accesible, `GET cfd_tunnel` devuelve
lista vacía: el túnel `civer-asus-local` no vive en esta cuenta o el token no
tiene permiso de túneles.

## Permisos reales de los tokens (API directa desde Lenovo, sin imprimir valores)

Tokens por ruta preexistente en Lenovo `C:\Users\Usuario\.config\cloudflare\`
(solo esos dos archivos existen ahí). Cloudflare solo por API directa.

| Prueba | `wrangler-token` | `dns-edit-token` |
|---|---|---|
| `GET /user/tokens/verify` | 200 active | 200 active |
| `GET /zones?name=civer.cloud` | ✅ 200, zona `1360d62c3203d67a99194881532c7fdd` active, cuenta `514541adce84c4e5ce4176f517c0a252` | 200 pero **lista vacía** (sin acceso a la zona) |
| `GET /zones?name=inea.mx` | ✅ 200 | ✅ 200 |
| `GET /accounts/{cuenta}/workers/scripts` | ✅ 200 (incl. `voicebox-registro`) | 🔴 403 código **10000** Authentication error |
| `GET /accounts/{cuenta}/workers/domains` | ✅ 200 (solo inea.mx: `control-remoto`, `voicebox`) | 🔴 403 **10000** |
| `GET /zones/{civer}/dns_records?name=voicebox.civer.cloud` | 🔴 403 **10000** | 🔴 403 **10000** |
| `GET/POST /zones/{civer}/workers/routes` | 🔴 403 `No access to the specified resource.` | 🔴 403 **10000** |
| `PUT /accounts/{cuenta}/workers/domains` voicebox.civer.cloud → `voicebox-registro` | 🔴 409 código **100117**: *"already has externally managed DNS records (A, CNAME, etc). Delete them first"* (también con `override_existing_dns_record/origin: true`) | — |

Conclusión medida: el `wrangler-token` ve la zona civer.cloud y puede atar
custom domains de Workers, pero **ningún token disponible puede leer/borrar
el DNS de civer.cloud** (10000) ni crear Workers Routes ahí. El registro DNS
muerto del túnel ASUS bloquea el custom domain (100117). Sin borrar ese
registro (o sin permiso DNS/Routes sobre civer.cloud) no hay vía API.

## Vía elegida (lista para activar en 1 paso)

Atar el **mismo Worker `voicebox-registro`** como custom domain
`voicebox.civer.cloud` (comportamiento idéntico a inea.mx: `/registro`,
proxy al túnel Kaggle registrado). Script listo y probado hasta el bloqueo:
`dominio-civer/activar.py` (+ `activar2.py` con override/route), copia en
Lenovo `F:\voicebox-civer\` (F: MEDIA-1TB, 818,3 GB libres medidos; nada en
C: salvo leer tokens preexistentes, nada en I: 2TB Mercado Libre).
En cuanto exista un token con DNS Edit sobre civer.cloud (o se borre a mano
el registro de `voicebox.civer.cloud`), correr en Lenovo:
`python F:\voicebox-civer\activar.py` → respalda DNS, borra solo el registro
conflictivo de voicebox, ata el custom domain y verifica con curl.

## Reversión / qué se tocó

- **Nada se modificó**: todos los intentos fueron lecturas o escrituras
  rechazadas (403/409). DNS de civer.cloud e inea.mx intactos; ningún otro
  subdominio tocado.
- DNS anterior de `voicebox.civer.cloud`: registro proxied externo (A/CNAME,
  detalle no legible por 10000) → túnel muerto 530/1033. Respaldo intentado en
  `F:\voicebox-civer\cf-dns-backup-voicebox-civer.json` quedó `[]` por el 403
  (no es el estado real; el estado real es el descrito aquí).
- Si se activa: revertir = `DELETE /accounts/{cuenta}/workers/domains/{id}`
  y recrear el CNAME anterior al túnel (valor en el respaldo que haga
  `activar.py` ya con permiso DNS, antes de borrar).
