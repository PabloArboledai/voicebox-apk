# Voicebox + Kaggle — casos de uso y aprovechamiento total

Documento AZ, 2026-12-14 09:47 MST (Ciudad Juárez). Estado vivo en los
`ESTADO-*.md`; este archivo explica **qué se puede hacer, cómo se aprovecha
cada recurso y qué reglas no se rompen**. Sin valores secretos: las
credenciales viven solo en bóveda cifrada / almacenes 600 por nodo y se
citan por ruta, nunca por valor.

## Reglas duras (órdenes de Rubén)

1. **Cero cómputo en locales de Rubén** (corrección 2026-12-12 21:14 MST):
   nada de generar voces en Lenovo/HP/ThinkPad ni en esta VM. Los nodos
   locales solo orquestan, descargan y guardan resultados. Todo el TTS
   corre en Kaggle.
2. **Solo audios Kaggle**: ningún audio TTS de otro origen se entrega como
   Voicebox. Si Kaggle no responde, se reporta el bloqueo, no se sustituye.
3. **Quemar la cuota, nada de ahorro**: la cuota GPU/CPU/TPU se usa al
   máximo y se reporta **consumida**, no preservada. Presentar cuota
   intacta como logro está prohibido.
4. **Nunca parar lo que ya corre**; el método nuevo se aplica a lo
   pendiente. Kernels ajenos (p. ej. `kmap-gateway`) no se cancelan sin
   orden expresa.
5. **Anti-carrera**: un solo push por cuenta a la vez, bajo lock del
   orquestador (fence), una sola cadena por túnel, jobs idempotentes con
   marcadores; descargar sin duplicar y verificar RIFF/tamaño antes de
   contar un audio.
6. Rubén nunca pasa credenciales: absorción única en bóveda, bootstrap
   tras reemplazo de VM, prueba E2E `kaggle quota` por nodo×cuenta
   (ver `LLAVES-KAGGLE-NODOS.md`).

## Qué es Voicebox hoy

- Estudio soberano de voz en español latino: **F5-TTS (Spanish-F5 de
  jpgallegoar) zero-shot**, clonación desde una muestra corta + texto de
  referencia. Candidato evaluado: Chatterbox Multilingual V3 es-mx-latam
  (MIT); lo que genera en vivo hoy es F5 (ver `MODELO-TTS.md`).
- **Catálogo 42 voces = 14 estudio + 28 creadores** (`CATALOGO-VOCES.md`,
  `catalogo-voces.json`), presets recuperados del repo
  `PabloArboledai/Kaggle-Omni-AI-Cluster` (`storage/voicebox_presets/`:
  42 JSON + 121 WAV). Presentaciones 42/42 generadas y verificadas
  (RIFF, 24 kHz) el 2026-12-12 01:49 MST.
- **Servicio** FastAPI en kernel Kaggle: `GET /health`, `GET /voices`,
  `POST /voices` (multipart campo `file`, crea voz clonada), `POST /tts`,
  `GET /jobs/{id}`, `GET /audio/{id}.wav`; cola serial, CORS, Bearer
  opcional, auto-sleep 90 min (ver `SERVICIO-VOCES.md`).
- **Registro estable** `https://voicebox.inea.mx` (Worker + Durable
  Object): `GET /registro` público devuelve el túnel vivo; los kernels
  hacen phone-home con token que vive solo en almacén seguro. La APK y
  los clientes consultan el registro, nunca una URL de túnel fija
  (ver `REGISTRO-ESTABLE.md`, `PHONE-HOME-I.md`).
- **APK Android** compilada en GitHub Actions (nada local), v1.0.2,
  repo `PabloArboledai/voicebox-apk`: texto → elegir voz → generar →
  escuchar/descargar/compartir; crear voz clonada grabando 10–30 s o
  subiendo audio; ajustes de registro/URL/token (ver `INSTALACION.md`,
  `APK-NUBE-COMPARATIVA.md`). Repo público sin secretos porque en
  privado Actions fallaba por minutos/facturación; reversible.
- Dominio original `voicebox.civer.cloud` bloqueado por permisos DNS
  (túnel ASUS muerto); activación lista en `dominio-civer/` cuando exista
  token DNS Edit sobre civer.cloud (ver `DOMINIO-CIVER-CLOUD.md`).

## Las 7 cuentas Kaggle y sus límites

Cuentas utilizables: `desintel`, `descargaintelectual`, `felipeoctavi0`,
`eduardolicatero`, `miguelmartinez119`, `pabloalboreda`,
`descargaintelectual7` (censo en `CENSO-CUENTAS-I.md`; principal
`fernandocarrerar` sin ruta alcanzable hoy).

| Recurso | Límite por cuenta | Total 7 cuentas | Uso en Voicebox |
|---|---|---|---|
| GPU (T4) | ~30 h/semana, sesión máx. 12 h | ~210 h/semana | batch GPU F5 `device=cuda`, audios largos |
| TPU | ~20 h/semana | ~140 h/semana | bench JAX; F5 no corre en TPU (stack CUDA) |
| CPU batch | cap 5 sesiones en cola/ejecución | 35 sesiones | batch CPU continuo, server CPU |
| GPU batch | cap 2 sesiones | 14 sesiones | server GPU + batch-gpu encolados |
| Sesión | máx. 12 h, sin IP pública ni inbound | — | túnel saliente + phone-home |

Refresh de cuota vigente: 2026-12-19. **Cuota GPU/TPU quemada al
2026-12-14 09:41 MST: 0 s en las 7 cuentas** — no por ahorro: la cola
global T4 no ha cedido slot (GPU QUEUED desde el 11 dic, con
`kmap-gateway` delante en la fila, intacto por regla 4). Lo que quema
sin parar es CPU: oleadas batch W/X en las 7 cuentas, 498 WAV continuo
verificados al baseline AY 09:33 MST y creciendo
(`audios/continuo-kaggle/`, índice en `audios/continuo/INDICE.md`).

## Cómo se aprovecha todo (patrones)

- **Batch CPU particionado**: el trabajo se reparte entre las 7 cuentas
  (p. ej. 42 presentaciones, oleadas W/X de continuo), cada kernel
  genera su partición y deja WAV + evidencia; al COMPLETE se descarga,
  se verifica RIFF/tamaño/duración y se encola la oleada siguiente.
  CPU F5 es lento (~28 min/audio largo): textos cortos/medianos en CPU,
  largos esperando GPU.
- **Batch GPU listo para entrar**: `voicebox-batch-gpu` (96 audios largos
  particionados, F5 en CUDA, `gpu-evidence.json` con nvidia-smi) encolado
  en 6/7 cuentas; al liberarse un slot T4 entra solo y la cuota empieza
  a quemarse. La 7ª oleada se re-empuja bajo lock al liberarse cap.
- **TPU**: bench `voicebox-tpu-bench` en cola TPU real; sirve para medir
  y para cargas JAX futuras, no para F5.
- **Server + registro**: un kernel server CPU vivo da servicio
  interactivo a la APK; el registro rota túneles y los clientes usan
  túnel directo por job (el proxy puede cambiar de servidor y
  `/jobs/{id}` daría "job no existe").
- **Continuo 24/7**: cadena única rotando las 42 voces con textos
  frescos (motivadores, resúmenes, frases con hora), vigilantes que
  re-empujan lo rechazado por cap cada 5–10 min y descargan sin
  duplicar. Una sola cadena por túnel: duplicar jobs saturó colas
  (26–32) y tumbó túneles el 12 dic; la lección quedó en `ESTADO-Q.md`.
- **Anti-carrera**: lock/fence antes de cada push, censo de kernels por
  cuenta antes de encolar (cap 2 GPU / 5 CPU), marcadores por oleada,
  reintentos con túnel fresco, nunca dos pushes a la misma cuenta.

## Casos de uso

| Caso | Cómo | Recurso |
|---|---|---|
| **Motívame** | Rubén dice "motívame": texto fresco inventado con hora de Juárez + avances, voz del catálogo, sin pedirle textos (`MOTIVAME.md`, `motivame.py`) | server/batch CPU |
| Audios motivadores para audífonos | variantes rotando 42 voces, frases y resúmenes del ecosistema, continuo | batch CPU 7 cuentas |
| Presentación de voces | una muestra por voz del catálogo 42/42 para elegir | batch CPU |
| Clonación de voz nueva | grabar/subir 10–30 s en la APK → `POST /voices` → TTS con esa voz | server Kaggle |
| Narración larga (capítulos, guiones) | particionar por cuenta, F5 CUDA al entrar GPU | batch GPU |
| Resúmenes hablados de avances | texto del estado real + hora, voz youtuber configurable | continuo |
| Servicio para otras apps | API compatible (`/tts`, `/voices`) vía registro estable, Bearer opcional | server + Worker |
| Conversación por voz (rumbo) | APK + botón de audífonos → audios recientes y diálogo en tiempo real | APK + server (no implementado aún) |
| Bench de aceleradores | medir GPU/TPU con evidencia `device=cuda`/`backend=tpu` | batch GPU / TPU bench |

## Índice de documentos

- `README.md` — índice y bitácora de órdenes.
- `INVENTARIO-VOICEBOX.md`, `CATALOGO-VOCES.md`, `catalogo-voces.json` —
  qué se recuperó y las 42 voces.
- `SERVICIO-VOCES.md`, `REGISTRO-ESTABLE.md`, `PHONE-HOME-I.md`,
  `MODELO-TTS.md`, `INFRA-KAGGLE.md` — servicio, registro, modelo, infra.
- `INSTALACION.md`, `APK-NUBE-COMPARATIVA.md` — APK en la nube.
- `LLAVES-KAGGLE-NODOS.md`, `CENSO-CUENTAS-I.md` — llaves por ruta y censo.
- `MOTIVAME.md` — flujo motívame. `ENTREGA-AUDIOS.md` — entregas.
- `ESTADO-*.md` — bitácora por coordinador (la generación viva es AY;
  este documento no toca procesos).
- `DOMINIO-CIVER-CLOUD.md`, `EGRESS-MALLA.md` — dominio y egress.
