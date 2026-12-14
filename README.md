# Voicebox APK + Kaggle — índice

Estudio de voz español latino (F5-TTS zero-shot, 42 voces) corriendo
**solo en Kaggle** (7 cuentas, batch CPU/GPU/TPU), con APK Android
compilada en GitHub Actions y registro estable `voicebox.inea.mx`.
Cero cómputo en locales de Rubén, solo audios Kaggle, cuota quemándose
al máximo. Casos de uso y aprovechamiento completo:
[CASOS-DE-USO-Y-APROVECHAMIENTO.md](CASOS-DE-USO-Y-APROVECHAMIENTO.md).

## Documentos
- Casos de uso / límites / anti-carrera: `CASOS-DE-USO-Y-APROVECHAMIENTO.md`
- Catálogo 42 voces: `CATALOGO-VOCES.md`, `catalogo-voces.json`
- Inventario recuperado: `INVENTARIO-VOICEBOX.md`
- Servicio y registro: `SERVICIO-VOCES.md`, `REGISTRO-ESTABLE.md`, `PHONE-HOME-I.md`
- Modelo e infra: `MODELO-TTS.md`, `INFRA-KAGGLE.md`
- APK: `INSTALACION.md`, `APK-NUBE-COMPARATIVA.md`
- Llaves (solo rutas) y censo: `LLAVES-KAGGLE-NODOS.md`, `CENSO-CUENTAS-I.md`
- Motívame: `MOTIVAME.md` · Entregas: `ENTREGA-AUDIOS.md`
- Bitácora por coordinador: `ESTADO-*.md`

---

# VOICEBOX-APK — orden Rubén 12:50 MST Dec 11 2026 (relay WhatsApp)
Objetivo: recuperar Voicebox (ex-ASUS, Kaggle voces/clonación) sin buscar en ASUS, re-levantar servicio GPU Kaggle, APK Android compilada EN LA NUBE (nada local), entregar .apk a Rubén por chat con evidencia de voz generada+clonada.
Coordinadores lanzados 12:52 MST: A inventario/recuperación, B APK nube, C servicio Kaggle. Contrato API común definido en briefs; URL configurable en la APK.
Entregables esperados: INVENTARIO-VOICEBOX.md, APK-NUBE-COMPARATIVA.md, SERVICIO-VOCES.md, voicebox.apk, muestras/

## Hallazgo buscador 2 WhatsApp 13:02 MST Dec 11
Voicebox = F5-TTS Spanish-F5 (jpgallegoar) zero-shot, dual T4 Kaggle, 8 cuentas, 40-42 voces, cinema_320 48kHz/24-bit EBU R128, bridge :17493 compat ElevenLabs/OpenAI, consola FastAPI :17520. Repo PabloArboledai/Kaggle-Omni-AI-Cluster master ca0d20f (verificar clonando). Kernel desintel voicebox-server COMPLETE 7 nov; datasets voicebox-web-assets (descargaintelectual/desintel). P0: fuente kernel no en monorepo -> kaggle kernels pull desintel ya (coordinador C). Llaves viejas en claro parity: NO reutilizar/copiar, nuevas por bóveda. Integrado a A/B/C 13:02.

## Buscador 3 WhatsApp 13:03 MST
Informe INVESTIGACION-KAGGLE-VOCES-2026-12-11.md. Cuota GPU no verificada (egress timeout 13:00, 3 cuentas): verificar con lock antes de kernel pesado. Chatterbox Multilingual V3 es-mx-latam MIT candidato principal, F5-Spanish fallback continuidad. API FastAPI + túnel Cloudflare + phone-home a registro estable que la APK consulta. APK GitHub Actions 3-8 min. Integrado a B/C 13:03.
Regla discos 13:07 MST: nada en C: Lenovo, discos con espacio, prohibido 2TB Mercado Libre. Avisados A/B/C.
Orden permanente 13:15 MST: Rubén nunca más pasa credenciales; absorción única Kaggle Voicebox en bóveda cifrada + bootstrap/auto-auth tras reemplazo VM. Coordinador E.
APK 1.0.2 (B2, 13:20 MST): fix multipart file, fallback /audio/{id}.wav, sin default duplicada, registro /registro. Commit 5fe45b0, run Actions 48867370322 verde 50s, sha256 1527c96e73b5c049813aae4456a9bbfe4c0946e686d18488531c80e433607a3a.
