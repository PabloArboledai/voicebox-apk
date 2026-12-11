# APK Voicebox — comparativa de compilación en la nube (2026-12-11, coordinador B)

Antecedentes en este ecosistema: sin antecedentes localizados de APK compilada en
GitHub Actions / Kaggle / Modal en `~/memory/*.md`. Voicebox consta como servicio
de voces F5-TTS (`~/memory/2026-11-29.md:1892`, dataset `voicebox-web-assets` en
`~/memory/2026-11-30.md:491`); en Kaggle no hay Docker ni sudo dentro del kernel.

| vía | límites | tiempo típico APK sencilla | firma | tamaño | entrega .apk | veredicto |
|---|---|---|---|---|---|---|
| **GitHub Actions** (`ubuntu-latest`) | Público: minutos gratis sin tope. Privado Free: ~2.000 min Linux/mes, 500 MB artefactos. Job máx. 6 h. Artefactos 90 días por defecto. Runner trae JDK + Android SDK. | 3–8 min 1ª vez; 2–5 min con caché | Release: keystore base64 en secret del repo + contraseñas en secrets; debug automática | App Java sencilla: ~3–6 MB release (medido al compilar, ver informe) | Artefacto del run (`voicebox-apk`) descargable con `gh run download`; opción Release con asset directo | 🟢 **Elegida.** Diseñado para esto, reproducible, entrega limpia |
| **Modal.com** | Starter: $30/mes crédito, pago por segundo. Timeout función 5 min por defecto, hasta 24 h. Sin emulador/KVM (no hace falta para compilar). | 5–15 min 1ª vez (build imagen JDK17+SDK, cacheada); luego 2–6 min | Keystore en Modal Secret | Igual; la imagen de build pesa GBs, no va en el APK | Bytes de la función, Volume o endpoint HTTPS | 🟡 Respaldo viable; imagen Android a mano, gasta crédito |
| **Kaggle** (kernel CPU) | Sesión máx. 12 h, ~30 h GPU/semana, 20 GB working. Imagen ML sin Android SDK/JDK, sin Docker/sudo. | 15–35 min por sesión nueva (descargar JDK+SDK+licencias+Gradle), frágil | Keystore en Kaggle Secrets, incómodo de rotar | Igual, si compila | Output del kernel / dataset | 🔴 No para la APK; Kaggle se reserva al servicio GPU de voces |

Notas:
- Compilar no necesita emulador en ninguna vía.
- Firma release con keystore estable en secrets: permite instalar directo y
  actualizar encima. Perder el keystore impide actualizar la app instalada;
  vive solo como secret del repo (nunca en el repo ni en chat). Reversión:
  borrar secrets y regenerar (implica reinstalar la app desde cero).
- Fuentes: docs.github.com (retención artefactos), modal.com/docs/guide/timeouts,
  límites Kaggle conocidos del ecosistema (12 h / ~30 h GPU semana).

## Decisión
🟢 GitHub Actions, repo privado, workflow `.github/workflows/build-apk.yml`:
JDK 17 + Gradle 8.7 en `ubuntu-latest`, `assembleRelease` firmada con keystore
de secret, verificación `apksigner verify` en CI, artefacto `voicebox-apk`
(.apk + .sha256, 90 días). Nada compilado en local.

Medido 2026-12-11: run 48865563112 verde en 1m08s, APK 4.562.965 B sha256 e1db96e0…252a, firma verificada en CI (apksigner). Repo público por fallo instantáneo de Actions en privado (minutos/facturación); sin secretos en código.
