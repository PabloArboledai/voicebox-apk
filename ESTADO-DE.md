# Coordinador DE VOICEBOX SOLO KAGGLE — cierre 00:04 MST Dec 16 (relevo DD caído por restart)

**Novedad real: mínima en Kaggle (rotación X, 2 COMPLETE→QUEUED por oleada), NO audios nuevos; docs pusheadas con recibo (ver commit DE).**

- Baseline DC 23:30 MST Dec 15: wav840, X11R+15Q+2C, Y fernandocarrerar cpu/cpu2/tpu RUNNING gpu QUEUED, W21C+7Q, kmap 7ERROR, cuota 0s/0s 8/8, docs 436f032 con recibo.
- Loops de DC muertos por restart; relanzados únicos vigilante pid824223 / repush pid825388, vivos al cierre, sin duplicar ni parar nada.
- DE1 censo 23:39–23:47 MST rc=0, 75/75 targets, quota_ok 8/8: W 21C+7Q sin cambio; X 11R+17Q+0C (miguelmartinez119 y descargaintelectual7 x-tpu COMPLETE→QUEUED por oleada, descargaintelectual x-tpu R→Q, pabloalboreda x-cpu Q→R); Y cpu/cpu2/tpu RUNNING gpu QUEUED; kmap 7 ERROR solo lectura intacto, nunca tocado. Tabla cuenta/cuota en ESTADO-DE1.md.
- 🔥 Cuota quemada GPU 0s/21600s y TPU 0s/72000s, reserved 0, en 8/8 cuentas (fernandocarrerar, desintel, descargaintelectual, felipeoctavi0, eduardolicatero, miguelmartinez119, pabloalboreda, descargaintelectual7), saldo GPU 6h + TPU 20h c/u, refresh 2026-12-19; w/x/y-gpu QUEUED, Kaggle sigue sin ceder GPU.
- DE2 descarga: 3 barridos Y4+X28 rc=0 (23:39/23:50/00:00 MST), cero descargas/duplicados (21 SKIP anti-duplicado 18 wav, 11 NO_COMPLETE; Y sin COMPLETE). Oleadas solo vía repush bajo lock, cero push directo.
- Verificado al cierre lectura propia: wav 840, bytes 912,947,296, markers 31, .part 0, espera 1.
- Cero cómputo en locales de Rubén, solo Kaggle, cero audios no-Kaggle, kmap intacto, credenciales solo por ruta nunca impresas, nada en /tmp.

Relevo DF: descargar Y cpu/cpu2/tpu al COMPLETE con de2-download.py, próximos COMPLETE entre los 11 X RUNNING, espera1, loops sin duplicar.
