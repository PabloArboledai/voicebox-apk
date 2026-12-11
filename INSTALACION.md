# Voicebox APK 1.0.1 — instalación y uso (Rubén)

## Instalar
1. Descarga `voicebox.apk` (4.562.965 bytes, sha256
   `e1db96e0299655324ceb43dc80703019cd1ac087af77d9b9ba76e3186bee252a`).
2. Ábrelo en el teléfono Android y acepta "Instalar de todas formas" /
   permitir instalación desde esta fuente (es firma propia, no Play Store).
3. Abre **Voicebox**. Al abrir consulta el registro estable
   (`https://voicebox.inea.mx/registro.json`, configurable en Ajustes) para
   descubrir la URL actual del túnel Kaggle; si no responde usa la URL manual.

## Usar
- Escribe el texto, elige voz del catálogo (40–42 voces F5-TTS + clonadas,
  `GET /voices`), pulsa **Generar voz**, espera la cola GPU, escucha,
  descarga (carpeta Descargas) o comparte el audio.
- Crear voz clonada: nombre + subir audio o grabar 10–30 s, **Crear voz clonada**.
- Ajustes: URL del servicio, URL de registro y token Bearer (si el servicio
  lo exige; se pega una vez y queda guardado en el teléfono, nunca en el repo).

## Compilación (nube, nada local)
GitHub Actions `PabloArboledai/voicebox-apk`, workflow `build-apk.yml`
(JDK 17 + Gradle 8.7, `assembleRelease`, firma release con keystore en
secrets del repo, `apksigner verify` en CI). Run verde 48865563112 en 1m08s
(1.0.0: run 48864198144 en 1m46s). Artefacto `voicebox-apk` retenido 90 días.
Nota: el repo nació privado pero Actions fallaba en 3–5 s sin ejecutar pasos
(minutos/facturación de cuenta privada); se pasó a público —el código no lleva
secretos— y compiló. Reversible a privado cuando se resuelva la facturación,
pero entonces los builds volverían a fallar hasta resolverla.
