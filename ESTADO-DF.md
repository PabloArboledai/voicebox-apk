# Coordinador DF VOICEBOX SOLO KAGGLE — cierre 00:40 MST Dec 16

**Novedad real: mínima en Kaggle (rotación X), NO audios nuevos; docs pusheadas con recibo (ver commit).**

- Baseline DE: wav840, X11R+17Q+0C, Y cpu/cpu2/tpu RUNNING gpu QUEUED, W21C+7Q, kmap 7ERROR, cuota 0s/0s 8/8, docs `883ccb6`.
- Loops muertos al inicio; relanzados únicos vigilante pid2121 / repush pid2572, vivos al cierre, sin duplicar.
- DF1 censo 00:15–00:23 MST rc=0, 75/75, quota_ok 8/8: W21C+7Q, X11R+17Q+0C (desintel x-tpu Q→R, miguelmartinez119 x-cpu R→Q), Y cpu/cpu2/tpu RUNNING, kmap 7 ERROR solo lectura intacto. Tabla en ESTADO-DF1.md.
- 🔥 Cuota quemada GPU 0s/21600s y TPU 0s/72000s, reserved 0, en 8/8 cuentas (fernandocarrerar, desintel, descargaintelectual, felipeoctavi0, eduardolicatero, miguelmartinez119, pabloalboreda, descargaintelectual7), saldo GPU 6h + TPU 20h c/u, refresh 2026-12-19; w/x/y-gpu QUEUED, Kaggle sigue sin ceder GPU.
- DF2 descarga: 3 barridos Y4+X28 rc=0, cero descargas/duplicados (SKIP anti-duplicado). Oleadas solo vía repush bajo lock.
- Verificado al cierre: wav840, bytes912,947,296, markers31, .part0, espera0.
- Cero cómputo locales Rubén, solo Kaggle, cero audios no-Kaggle, kmap intacto, credenciales por ruta, nada en /tmp.

Relevo DG: descargar Y cpu/cpu2/tpu al COMPLETE con df2-download.py, próximos COMPLETE entre los 11 X RUNNING, loops pid2121/2572 sin duplicar.
