# Coordinador DP VOICEBOX SOLO KAGGLE — cierre 06:30 MST Dec 16

**Novedad real: SÍ en Kaggle (X 4R→7R), NO audios nuevos.**

- **Baseline DO:** wav894, X4R+23Q+1C, Y `fernandocarrerar` 3C+gpu QUEUED, W21C+7Q, kmap 7ERROR, cuota 0s/0s 8/8, commit `83fab6d` sin recibo.
- **DP1 censo 06:03–06:20 MST rc=0, 75/75 targets, quota_ok 8/8** (intento 1 con 35 restantes_exc por proxy, resume rehízo los 35): W **21C+7Q** sin cambio; X **7R+21Q+0C** (felipeoctavi0/eduardolicatero/miguelmartinez119 x-tpu QUEUED→RUNNING; `pabloalboreda x-cpu` COMPLETE→QUEUED por oleada); Y cpu/cpu2/tpu COMPLETE, gpu QUEUED; kmap **7 ERROR** solo lectura intacto, nunca tocado. Tabla cuenta/cuota en ESTADO-DP1.md.
- 🔥 **Cuota quemada GPU 0s/21600s y TPU 0s/72000s, reserved 0, en 8/8 cuentas** (fernandocarrerar, desintel, descargaintelectual, felipeoctavi0, eduardolicatero, miguelmartinez119, pabloalboreda, descargaintelectual7), saldo GPU 6h + TPU 20h c/u, refresh 2026-12-19; w/x/y-gpu QUEUED, Kaggle sigue sin ceder GPU.
- **DP2 descarga:** 3 barridos Y4+X28 rc=0 (06:03/06:15/06:28 MST), **cero descargas/duplicados** (SKIP anti-duplicado, 8 gpu QUEUED). Restart de runtime ~06:14 MST mató watch y loops; relanzados únicos **vigilante pid4447 / repush pid4548** vivos al cierre, sin duplicar. Oleadas solo vía repush bajo lock, cero push directo.
- **Verificado al cierre lectura propia 06:30 MST:** wav **894**, bytes **975,584,980**, RIFF **894/894**, markers 34, `.part` 0, espera 0, cero wav 0B.
- Cero cómputo en locales de Rubén, solo Kaggle, cero audios no-Kaggle, credenciales solo por ruta nunca impresas, nada en `/tmp`.
- Docs: commit DP sobre DO `83fab6d`; recibo push en informe final (si egress timeoutea, relevo DQ verifica `ls-remote == HEAD` sin duplicar commit).

**Relevo DQ:** próximos COMPLETE entre los 7 X RUNNING, loops pid4447/4548 sin duplicar, recibo push DP si pendiente. Y solo queda gpu QUEUED.
