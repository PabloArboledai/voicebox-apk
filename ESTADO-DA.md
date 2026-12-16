# Coordinador DA VOICEBOX SOLO KAGGLE — cierre 22:33 MST Dec 15

**Novedad real: mínima en Kaggle (2 COMPLETE X→QUEUED por oleada), NO audios nuevos; docs pusheadas con recibo (ver git log).**

- Baseline CZ: wav840, X13R+13Q+2C, Y `fernandocarrerar` cpu/cpu2/tpu RUNNING gpu QUEUED, W21C+7Q, kmap 7ERROR, cuota 0s/0s 8/8, docs `807b1c4` con recibo.
- DA1 censo rc=0, 75/75 targets, quota_ok 8/8: W **21C+7Q** sin cambio; X **13R+15Q+0C** (`felipeoctavi0 x-tpu` y `eduardolicatero x-tpu` COMPLETE→QUEUED por oleada repush); Y cpu/cpu2/tpu **RUNNING**, gpu QUEUED; kmap **7 ERROR** solo lectura intacto, nunca tocado. Tabla cuenta/cuota en ESTADO-DA1.md.
- 🔥 Cuota quemada GPU 0s/21600s y TPU 0s/72000s, reserved 0, en 8/8 cuentas (fernandocarrerar, desintel, descargaintelectual, felipeoctavi0, eduardolicatero, miguelmartinez119, pabloalboreda, descargaintelectual7), saldo GPU 6h + TPU 20h c/u, refresh 2026-12-19; w/x/y-gpu QUEUED, Kaggle sigue sin ceder GPU.
- DA2 descarga: 3 barridos Y4+X28 rc=0 (22:08/22:19/22:29 MST), cero descargas/duplicados (21 SKIP anti-duplicado 18 wav, 11 NO_COMPLETE). Oleadas solo vía repush bajo lock, cero push directo.
- Verificado al cierre lectura propia: wav **840**, bytes **912,947,296**, RIFF **840/840**, markers 31, `.part` 0, espera 0, cero wav 0B. Vigilante pid316934 / repush pid316935 únicos vivos todo el ciclo, nada parado ni duplicado.
- Cero cómputo en locales de Rubén, solo Kaggle, cero audios no-Kaggle, credenciales solo por ruta nunca impresas, nada en `/tmp`.

**Relevo DB:** descargar Y cpu/cpu2/tpu al COMPLETE con `da2-download.py`, próximos COMPLETE entre los 13 X RUNNING, loops sin duplicar, docs DA con recibo.
