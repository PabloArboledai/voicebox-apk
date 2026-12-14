# Investigación voces Kaggle + APK nube — 2026-12-11 (agente buscador WhatsApp)

## Lo que ya tenemos
- Voicebox original = F5-TTS (finetune español jpgallegoar/F5-Spanish) en dual T4 Kaggle, 40-42 voces, cinema_320 48kHz/24-bit EBU R128, bridge :17493 compat ElevenLabs/OpenAI, consola FastAPI :17520. Repo PabloArboledai/Kaggle-Omni-AI-Cluster master ca0d20f. Fuente: docs/conversations-md/asus/Proyecto Voicebox Antigravity con Kaggle__1283fbb0.md
- Kernel desintel voicebox-server COMPLETE 7 nov; pabloalboreda worker COMPLETE 7 nov, server CANCELLED; descargaintelectual server CANCELLED. Datasets voicebox-web-assets en descargaintelectual y desintel. Fuente: docs/KAGGLE_FLEET.md (inventario 2026-11-29)
- Cuentas CLI distintas: 8 (principal fernandocarrerar + 7 testing: desintel, descargaintelectual, felipeoctavi0, eduardolicatero, miguelmartinez119, pabloalboreda, descargaintelectual7). Tokens solo por ruta ~/.kaggle/testing-accounts.json, nunca valores.
- Cuota histórica 2026-11-29: GPU restante total ~224 h entre 8 cuentas. Chequeo en vivo 2026-12-11 ~13:00 MST: kaggle quota en índices 0/1/5 sin respuesta (timeout 60 s c/u, egress) — cuota actual NO verificada; verificar antes de lanzar kernel pesado.
- Build farm de compilación COMPLETE en desintel y pabloalboreda, código NO en repo.
- Modal.com: sin cuenta/credencial localizada (solo cookies de visita); Starter $30/mes crédito según docs revisadas en HA_KAGGLE_POOL_CLOUD.md.

## Límites Kaggle reales
Sesión máx 12 h GPU/CPU (9 h TPU), ~30 h GPU/semana/cuenta (refresh sábado 00:00 UTC), 20 h TPU/semana, 2x T4 16 GB, 4 CPU, ~29 GB RAM, 20 GB /kaggle/working, sin IP pública ni inbound, 2 sesiones GPU + 5 CPU simultáneas por cuenta. Cuota corre mientras la sesión GPU está abierta. Servir API permanente desde Kaggle no es viable (server farming prohibido): solo prototipo efímero con túnel saliente Cloudflare + phone-home, como ya hacía Voicebox (voicebox.civer.cloud).

## Modelos TTS/clonación para 1xT4, español
| Modelo | Licencia | Español/clon | VRAM est. | Veredicto |
|---|---|---|---|---|
| Chatterbox Multilingual V3 + es-mx-latam | MIT código+pesos | 23 idiomas, finetune LatAm dedicado, ref 5-10 s sin transcript | 4-6 GB | Principal: licencia limpia + latino dedicado. Riesgo: pip fija torch==2.6.0, instalar con --no-deps/venv; retirado ago-2026, fijar versión |
| F5-TTS + F5-Spanish | MIT código, pesos base CC-BY-NC | Finetune 218 h español, ref 3-10 s + transcript exacta | 2-4 GB | Fallback/continuidad Voicebox original, el más ligero |
| CosyVoice 3 0.5B | Apache-2.0 | 9 idiomas incl. español, zero-shot, streaming 150 ms | 2.5-6 GB | Alternativa fuerte, repo pesado de instalar |
| Qwen3-TTS Base 0.6/1.7B | Apache-2.0 | 10 idiomas, clon 3 s, streaming | 4-8 GB | Experimento: BF16 pensado Ampere+, T4 Turing riesgo NaN/lentitud |
| XTTS-v2 | CPML no comercial | 17 idiomas, ref ≥6 s | ~4 GB | Solo no comercial, Coqui cerró |
| Kokoro-82M | Apache-2.0 | Español, sin clonación, CPU | CPU | Voces fijas de respaldo sin GPU |

## API para la APK
Kernel Kaggle GPU corre FastAPI (uvicorn) con el modelo cargado 1 vez; túnel saliente cloudflared quick tunnel o dominio propio; phone-home registra URL viva en un registro estable (Lenovo/Worker) que la APK consulta al arrancar, porque la URL del túnel cambia por sesión. Endpoints: GET /health, GET /voces, POST /clonar (multipart audio ref + nombre), POST /generar {texto, voz_id, idioma} -> wav/mp3 o job_id + GET /job/{id}. Auth Bearer por bóveda, nunca en APK en claro más allá de clave de cliente rotable. Cola 1 trabajo GPU a la vez, timeout y auto-sleep/preemption para no quemar cuota (mecanismo ya existía). Respaldo Modal: mismo FastAPI como web endpoint scale-to-zero, T4 ~$0.59/h, crédito $30/mes ≈ 50 h T4/mes si se crea cuenta.

## APK en la nube
| Vía | Tiempo | Firma | Veredicto |
|---|---|---|---|
| GitHub Actions ubuntu-latest | 3-8 min 1ª vez, 2-5 con caché | Keystore base64 en secrets | Elegida: JDK+Android SDK preinstalados, artefacto descargable, reproducible |
| Modal.com | 5-15 min 1ª vez imagen JDK+SDK | Secret Modal | Respaldo, gasta crédito, imagen a mano |
| Kaggle kernel CPU | 15-35 min/sesión, frágil sin SDK/Docker/sudo | Kaggle Secrets | No para APK; Kaggle para GPU voces |

## Recomendación y pasos
1. Pull del kernel desintel voicebox-server + clonar Kaggle-Omni-AI-Cluster; inventario voces/datasets voicebox-web-assets.
2. Verificar cuota/slots en vivo (egress) y lock kaggle-testing antes de cualquier push.
3. Kernel nuevo desintel: Chatterbox es-mx-latam principal + F5-Spanish fallback, FastAPI + túnel + phone-home, auto-sleep.
4. APK en repo GitHub, workflow Actions assembleRelease firmado, artefacto .apk + sha256; URL API configurable + registro estable.
5. Prueba E2E: clonar voz de muestra, generar español latino, audio de evidencia, tiempos medidos; entregar APK por chat.
6. Si Kaggle falla cuota/egress: Modal Starter como endpoint de respaldo con el mismo código.
