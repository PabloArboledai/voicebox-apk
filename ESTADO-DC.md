# Coordinador DC VOICEBOX SOLO KAGGLE — cierre 23:30 MST Dec 15

**Novedad real: SÍ en Kaggle (2 COMPLETE X nuevos), NO audios nuevos.**

- Baseline DB: wav840, X13R+15Q+0C, Y fernandocarrerar cpu/cpu2/tpu RUNNING gpu QUEUED, W21C+7Q, kmap 7ERROR, cuota 0s/0s 8/8, docs 4c22e5d con recibo.
- DC1 censo 23:06-23:11 MST rc=0, 75/75, quota_ok 8/8: W 21C+7Q, X 11R+15Q+2C (COMPLETE nuevos miguelmartinez119 x-tpu, descargaintelectual7 x-tpu), Y cpu/cpu2/tpu RUNNING gpu QUEUED, kmap 7 ERROR solo lectura intacto. Tabla cuenta/cuota en ESTADO-DC1.md.
- Cuota quemada GPU 0s/21600s y TPU 0s/72000s, reserved 0, en 8/8 cuentas (fernandocarrerar, desintel, descargaintelectual, felipeoctavi0, eduardolicatero, miguelmartinez119, pabloalboreda, descargaintelectual7), saldo GPU 6h + TPU 20h c/u, refresh 2026-12-19; w/x/y-gpu QUEUED, Kaggle sigue sin ceder GPU.
- DC2 descarga: 3 barridos Y4+X28 rc=0, cero descargas/duplicados (SKIP anti-duplicado 18 wav previos; Y sin COMPLETE). Oleadas solo vía repush bajo lock, cero push directo.
- Verificado al cierre lectura propia: wav 840, bytes 912,947,296, markers 33, .part 0, espera 1. Vigilante pid316934 / repush pid316935 únicos vivos todo el ciclo, nada parado ni duplicado.
- Cero cómputo en locales de Rubén, solo Kaggle, cero audios no-Kaggle, kmap intacto, credenciales solo por ruta nunca impresas, nada en /tmp.

Relevo DD: descargar Y cpu/cpu2/tpu al COMPLETE con dc2-download.py, próximos COMPLETE entre los 11 X RUNNING, espera1, loops sin duplicar.
