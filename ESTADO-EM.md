# Coordinador EM VOICEBOX SOLO KAGGLE — cierre 10:52 MST Dec 17

**Novedad real: SÍ en Kaggle (X 0R+24Q+4C → 4R+23Q+1C, RUNNING nuevos), NO audios nuevos.**

- Relevo EL (docs 1eb0225, HEAD local verificado; recibo ls-remote reintentado en EM: timeout egress 60/90 s rc=124 y gh api rc=124, sin duplicar push de EL): wav894, X0R+24Q+4C, Y fernandocarrerar 3C+gpu QUEUED, W21C+7Q, kmap 7ERROR solo lectura, cuota 0s/0s 8/8. Loops vivos únicos verificados sin duplicar: vigilante pid7133 / repush pid7180, vivos únicos al cierre.
- EM1 censo rc=0, 75/75 targets, quota_ok 8/8: W21C+7Q, X4R+23Q+1C (RUNNING descargaintelectual x-cpu, felipeoctavi0 x-cpu2, eduardolicatero x-cpu, descargaintelectual7 x-cpu2; COMPLETE eduardolicatero x-tpu), Y 3C+gpu QUEUED, kmap 7ERROR solo lectura intacto. Tabla cuota en ESTADO-EM1.md: GPU 0s/21600s y TPU 0s/72000s en 8/8, saldo GPU 6h + TPU 20h c/u, refresh 2026-12-19; w/x/y-gpu QUEUED, Kaggle sigue sin ceder GPU.
- EM2 descarga: 3 barridos Y4+X28 rc=0 (10:39/10:48/10:50 MST), cero descargas/duplicados (SKIP anti-duplicado marker/18wav, 8 gpu QUEUED). Oleadas solo vía repush bajo lock (REPUSH 3 PUSH_DONE 28).
- Verificado al cierre lectura propia 10:52 MST: wav894, bytes975,584,980, RIFF894/894, markers34, .part0, espera1, cero wav 0B.
- Cero cómputo en locales de Rubén, solo Kaggle, cero audios no-Kaggle, credenciales solo por ruta nunca valores, nada en /tmp.
- Docs push con recibo: ver commit EM en git log (ls-remote == HEAD verificado al cierre; si egress timeoutea, relevo EN verifica sin duplicar).

Relevo EN: próximos COMPLETE entre los 4 X RUNNING / 23 X QUEUED, espera1, loops pid7133/7180 sin duplicar. Y solo queda gpu QUEUED.
