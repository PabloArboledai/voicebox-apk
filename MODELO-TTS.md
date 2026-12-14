# VOICEBOX-APK — Modelo TTS + clonación zero-shot en español (1× T4 16 GB, Kaggle)

Fecha: 2026-12-11 (MST) · Sub-tarea MODELO, coordinador C · Investigación web, sin descargar modelos grandes, sin ASUS.
Requisito: español (latino), clonación zero-shot, `pip install` en kernel Kaggle, descarga HF pública sin gate, 1× T4 16 GB (Turing sm75, sin BF16 por hardware).

## Veredicto

- 🟢 **Principal: Chatterbox Multilingual V3 (Resemble AI)** — MIT código **y** pesos, español nativo entre 23 idiomas, finetune dedicado **LatAm `ResembleAI/Chatterbox-Multilingual-es-mx-latam`** (CER 0,46 % según Resemble), 500 M, descarga efectiva ~3,2 GB, cabe de sobra en T4. Único candidato con licencia comercial limpia + español latino dedicado + API pip simple sin transcript de referencia.
- 🟢 **Fallback: F5-TTS + finetune español `jpgallegoar/F5-Spanish`** — continuidad directa con el Voicebox original (Flow Matching), 218 h de español, checkpoint ~1,35 GB, el más ligero/rápido en T4. 🟡 Licencia ambigua (ver abajo) y exige transcripción exacta del audio de referencia.
- 🟡 **XTTS-v2**: calidad español probada y API madura, pero 🔴 licencia CPML no comercial sin vía comercial activa (Coqui cerró en dic-2023). Solo si el uso es estrictamente no comercial.
- 🟡 **Qwen3-TTS (0.6B/1.7B-Base)**: Apache-2.0 y español, más nuevo, pero pesos BF16 + ecosistema pensado para Ampere+; en T4 (Turing) riesgo real de NaN/lentitud. No es claramente mejor **en esta GPU**, queda como experimento, no como principal.

## Tabla comparativa

| Criterio | a) F5-TTS base + F5-Spanish | b) XTTS-v2 (coqui-tts) | c) Chatterbox Multilingual V3 ⭐ | d) Qwen3-TTS Base |
|---|---|---|---|---|
| Licencia código | MIT | MPL-2.0 (fork Idiap) | **MIT** | Apache-2.0 |
| Licencia pesos | Base oficial **CC-BY-NC** (datos Emilia); finetune español declarado **cc0-1.0** en SHARED.md 🟡 conflicto: deriva del base NC, no asumir uso comercial sin revisión | **CPML 1.0.0, solo no comercial** (modelo y salidas); sin vía comercial activa 🔴 | **MIT** (model card HF `license: mit`) 🟢 comercial OK; salidas con watermark Perth imperceptible | **Apache-2.0** 🟢 |
| Español | Base oficial: ❌ solo EN+ZH. Finetune `jpgallegoar/F5-Spanish`: ✅ 218 h (VoxPopuli + Crowdsourced + TEDx) | ✅ 1 de 17 idiomas, clonación cross-lingual | ✅ 1 de 23; **finetune dedicado es-mx-latam** y es-es; V3 mejora similitud y reduce alucinaciones | ✅ 1 de 10 idiomas |
| Calidad es (esperada) | 🟡 Buena prosodia Flow Matching, pero finetune comunitario 2024, datos parlamentarios/TEDx (registro formal, acento mixto); techo ≤30 s por generación (ref+gen) | 🟢 Muy probada, natural, transfiere emoción/estilo; modelo congelado desde 2023 | 🟢 Estado del arte abierto según Resemble (benchmark vs ElevenLabs, sesgo del vendor 🟡); CER es-mx-latam 0,46 % publicado por Resemble; control de exageración | 🟢 Alta en papel (clon 3 s, streaming), sin evidencia específica de acento latino |
| Ref. necesaria | Audio 3–10 s **+ transcripción exacta** (o ASR extra que consume VRAM) | Audio ≥6 s, sin transcript | Audio ~5–10 s, sin transcript; la ref debe coincidir en idioma o hereda acento (mitigar `cfg_weight=0`) | Audio ≥3 s (+ transcript según modo) |
| Descarga | ~1,35 GB checkpoint + vocoder Vocos | ~2,09 GB (`model.pth` 1,87 + `dvae.pth` 211 MB + speakers) | **~3,2 GB efectivos** (`t3_mtl23ls_v3` 2,14 + `s3gen` 1,06 + `ve` 5,7 MB). ⚠️ El repo HF completo suma 13,9 GB: nunca `snapshot_download` sin `allow_patterns` | 0.6B: ~1,8 GB + tokenizer 0,68 GB; 1.7B: ~3,9 GB + 0,68 GB |
| VRAM inferencia (est., sin cifra oficial en ningún caso 🟡) | ~2–4 GB fp32 | ~2,5 GB cargado, pico ~4 GB | ~4–6 GB fp32 (pesos 3,2 GB + activaciones/KV); NVIDIA cita ~3,5 GB para su build multilingüe cuantizada | 0.6B ~4 GB; 1.7B ~6–8 GB (BF16) |
| ¿Cabe 1×T4 16 GB? | 🟢 Sobrado | 🟢 Sobrado | 🟢 Sobrado (fp32, sin BF16) | 🟡 Cabe, pero BF16 sin hardware en Turing → emulación lenta o fp16 con riesgo NaN documentado en pre-Ampere |
| Paquete pip | `f5-tts` (PyPI 1.1.17 verificado; README pide Python ≥3.10, torch aparte, FFmpeg) | `coqui-tts` **0.28.0** (fork Idiap mantenido; el `TTS` original está sin mantener desde 2023). Python ≥3.10 <3.15, torch ≥2.2 | `chatterbox-tts` **0.1.7**. Python ≥3.10 (probado 3.11) | `qwen-tts` (`pip install -U qwen-tts`; versión no fijada aquí) |
| Gate HF | 🟢 Público | 🟢 Público, pero exige aceptar CPML: `COQUI_TOS_AGREED=1` en kernel | 🟢 Público, sin gate | 🟢 Público |
| Riesgo Kaggle | 🟢 Bajo: no fija torch, convive con el torch de Kaggle; deps ligeras (vocos, librosa). Finetune español: cargar ckpt+vocab a mano, no es el default del paquete | 🟡 Medio: desde 0.27.4 torch/torchaudio (y `torchcodec` si torch ≥2.9) se instalan aparte; toolkit grande con muchas deps | 🟠 **El mayor riesgo de los tres**: `pyproject` fija `torch==2.6.0`, `torchaudio==2.6.0`, `transformers==4.46.3`, `diffusers==0.29.0`, `librosa==0.11.0`, `resemble-perth`, `s3tokenizer`. `pip install` a secas **degrada el torch de Kaggle** (2.10/2.11) y puede romper el resto del kernel. Mitigación en el snippet | 🟠 Alto en T4: BF16/flash-attn pensados para Ampere+; FlashAttention-2 no soporta Turing |
| Mantenimiento | 🟢 Activo (v1 base mar-2025) | 🟡 Código mantenido (Idiap), pesos congelados 2023 | 🟡 **Retirado como investigación desde ago-2026**, sin soporte ni updates; pesos/código MIT siguen públicos. Riesgo aceptable si se fija versión | 🟢 Activo (ene-2026) |

## Código mínimo por candidato (ref + texto es → wav)

### a) F5-Spanish (fallback)

```python
# !pip install -q f5-tts==1.1.17 soundfile
from huggingface_hub import hf_hub_download
from f5_tts.api import F5TTS
import soundfile as sf

ckpt = hf_hub_download("jpgallegoar/F5-Spanish", "model_1200000.safetensors")  # verificar nombre exacto en el repo
vocab = hf_hub_download("jpgallegoar/F5-Spanish", "vocab.txt")
tts = F5TTS(model="F5TTS_Base", ckpt_file=ckpt, vocab_file=vocab, device="cuda")
wav, sr, _ = tts.infer(
    ref_file="ref_es.wav",
    ref_text="Transcripción exacta del audio de referencia.",
    gen_text="Hola, esta es la voz clonada hablando español latino.",
    nfe_step=32,          # 16 = más rápido, leve pérdida
    file_wave="salida.wav",
)
```

🟡 Verificar en el repo HF el nombre exacto del checkpoint del finetune antes del kernel (los espejos muestran `model.safetensors` 1,35 GB / `model_last.pt` 5,39 GB: descargar solo el safetensors).

### b) XTTS-v2

```python
# !pip install -q coqui-tts==0.28.0
import os; os.environ["COQUI_TOS_AGREED"] = "1"   # aceptación CPML no interactiva
import torch
from TTS.api import TTS

tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2").to("cuda")
tts.tts_to_file(
    text="Hola, esta es la voz clonada hablando español latino.",
    speaker_wav="ref_es.wav",   # >= 6 s
    language="es",
    file_path="salida.wav",
)
```

### d) Qwen3-TTS (experimento, no principal en T4)

```python
# !pip install -q -U qwen-tts soundfile
# from qwen_tts import Qwen3TTSModel
# model = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-0.6B-Base", device_map="cuda:0", dtype=torch.float16)
# ⚠️ BF16 nativo en Turing: validar NaN/latencia con una frase antes de adoptarlo.
```

## ⭐ Snippet recomendado listo para kernel Kaggle (Chatterbox Multilingual V3)

Estrategia anti-degradación de torch: primero intentar `--no-deps` + deps mínimas sobre el torch de Kaggle; si el import/generación falla, plan B en sesión limpia aceptando el pin `torch==2.6.0` (kernel dedicado solo a TTS, reiniciar tras instalar).

```python
# ===== Celda 1: instalación (kernel Kaggle, GPU T4) =====
# Plan A (preferido): no tocar el torch de Kaggle
# !pip install -q --no-deps chatterbox-tts==0.1.7
# !pip install -q resemble-perth s3tokenizer librosa==0.11.0 conformer omegaconf
# Plan B (si Plan A falla al importar/generar): sesión limpia y reiniciar kernel
# !pip install -q chatterbox-tts==0.1.7   # fija torch==2.6.0 + transformers==4.46.3

# ===== Celda 2: inferencia clonación es =====
import torch, torchaudio as ta
assert torch.cuda.is_available(), "Activar GPU T4 en Kaggle"
print(torch.__version__, torch.cuda.get_device_name(0),
      round(torch.cuda.get_device_properties(0).total_memory / 1e9, 1), "GB")

from chatterbox.mtl_tts import ChatterboxMultilingualTTS

model = ChatterboxMultilingualTTS.from_pretrained(device="cuda", t3_model="v3")
# Descarga pública sin gate desde ResembleAI/chatterbox (~3,2 GB efectivos)

REF = "ref_es.wav"        # 5-10 s, español latino, limpio, mono
TEXTO = ("Hola, soy la voz clonada de Voicebox. "
         "Esta prueba verifica la síntesis en español latino en una sola T4.")

wav = model.generate(
    TEXTO,
    language_id="es",
    audio_prompt_path=REF,
    exaggeration=0.5,     # default recomendado; 0.7 = más expresivo
    cfg_weight=0.5,       # bajar a 0.3 si la ref habla rápido; 0 si hereda acento ajeno
)
ta.save("salida_es.wav", wav, model.sr)   # 24 kHz
print("OK salida_es.wav", wav.shape, "sr", model.sr,
      "VRAM pico GB", round(torch.cuda.max_memory_allocated() / 1e9, 2))
```

Notas de operación:
- 🟢 Textos largos: trocear por frases (≤ ~200 caracteres) y concatenar wavs; Chatterbox degrada con párrafos largos (alucinación/repetición, mitigada en V3 pero no eliminada).
- 🟡 Variante a probar en segunda pasada: finetune `ResembleAI/Chatterbox-Multilingual-es-mx-latam` (CER 0,46 % publicado). La API pública documentada carga V3 genérico con `t3_model="v3"`; el pack LatAm puede requerir cargar su checkpoint T3 a mano — no asumir `from_pretrained` directo sin verificarlo en el kernel.
- 🟡 Watermark Perth en toda salida: imperceptible, sobrevive a MP3/edición. Tenerlo en cuenta si el APK redistribuye audio.
- 🟡 Proyecto retirado (ago-2026): fijar `chatterbox-tts==0.1.7` y cachear pesos; no depender de updates.

## Riesgos Kaggle (resumen)

| Riesgo | Nivel | Mitigación |
|---|---|---|
| Chatterbox degrada torch/transformers del kernel | 🟠 | Plan A `--no-deps`; Plan B kernel dedicado + reinicio |
| Descargar repo HF completo de Chatterbox (13,9 GB) | 🟡 | Dejar que `from_pretrained` baje solo lo necesario; nunca snapshot sin patrones |
| T4 Turing sin BF16 (Qwen3, flash-attn) | 🟠 | Principal y fallback corren fp32/fp16; Qwen solo experimento |
| Licencia XTTS CPML / F5 base CC-BY-NC si el APK monetiza | 🔴/🟡 | Principal MIT elimina el problema |
| Cuota/sesión Kaggle y re-descarga por sesión | 🟡 | Cachear pesos en dataset Kaggle propio tras la primera descarga verificada |

## Fuentes (oficiales primero)

- Chatterbox HF (MIT, es, V3, pack es-mx-latam, quickstart): https://huggingface.co/ResembleAI/chatterbox/blob/main/README.md
- Chatterbox archivos/tamaños: https://huggingface.co/ResembleAI/chatterbox/tree/main
- Chatterbox PyPI 0.1.7: https://pypi.org/project/chatterbox-tts/
- Chatterbox V3 + CER es-mx-latam + retiro ago-2026: https://www.resemble.ai/resources/chatterbox-multilingual-v3-tts-with-embedded-watermarking-for-25-languages
- F5-Spanish en SHARED.md (218 h, cc0-1.0): https://huggingface.co/SPRINGLab/SPRING_F5/blob/main/f5_tts/infer/SHARED.md
- f5-tts PyPI: https://pypi.org/project/f5-tts/1.1.17/
- coqui-tts PyPI 0.28.0 (fork Idiap, Python/torch): https://pypi.org/project/coqui-tts/0.28.0/
- XTTS-v2 tamaños (espejo del repo coqui): https://huggingface.co/tts-hub/XTTS-v2/tree/main
- Comparativas secundarias (VRAM/licencias, marcadas como estimación): https://nexgpu.net/en/models/xtts/ · https://localaimaster.com/blog/qwen3-tts-local-setup · https://docs.nvidia.com/ace-for-games/chatterbox-tts/nvigi-chatterbox-model-card.html

🟡 Honestidad de evidencia: ninguna VRAM es cifra oficial del vendor (todas derivadas de tamaño de pesos + reportes secundarios); la calidad en español no se escuchó en esta sub-tarea — validar con 3 frases + ref latina real en el primer kernel y comparar V3 vs es-mx-latam vs F5-Spanish antes de cerrar el modelo del APK.
