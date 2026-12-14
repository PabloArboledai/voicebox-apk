# Flujo 'motívame' Voicebox (orden Rubén 17:21 MST Dec 11)
Nunca pedirle textos a Rubén: se inventan frescos con hora de Ciudad Juárez,
motivadores y resumen de avances recientes del ecosistema.
Comando: `python3 ~/workspace/voicebox-apk/motivame.py [--voz midudev] [--salida audios/motivame.wav]`
- Texto generado en el momento (hora hablada + últimos avances 🟢 de README/SERVICIO-VOCES).
- Voz youtuber del catálogo (default midudev; cualquier id de catalogo-voces.json),
  sube su muestra del preset si el servidor no la tiene.
- Base default https://voicebox.inea.mx (registro estable); egress VM vía socks
  (VOICEBOX_SOCKS=0 en Lenovo/directo). VOICEBOX_API_KEY solo por entorno.
- Prioridad 17:13/17:21: audios/mensaje-ruben-1713.wav y respuesta-resultados.wav
  con las frases de audios/textos-1713-1721.md (hora actualizada al generar),
  luego 42 del catálogo, luego lote masivo 6 cuentas.
