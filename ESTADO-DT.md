# Coordinador DT VOICEBOX SOLO KAGGLE — cierre 17:15 MST Dec 16

**Novedad real: SÍ en Kaggle (X 17R+8Q+3C → 6R+11Q+11C), NO audios nuevos.**

- Baseline DS: wav894, X17R+8Q+3C, Y `fernandocarrerar` 3C+gpu QUEUED, W21C+7Q, kmap 7ERROR, cuota 0s/0s 8/8, docs `4bc9ed5`. Loops muertos; relanzados únicos **vigilante pid6242 / repush pid6754**, vivos al cierre, sin duplicar.
- DT1 censo 16:52–16:57 MST rc=0, 75/75 targets, quota_ok 8/8: W **21C+7Q** sin cambio; X **6R+11C+11Q** (8 COMPLETE nuevos ya con wav previos); Y cpu/cpu2/tpu COMPLETE, gpu QUEUED; kmap **7 ERROR** solo lectura intacto, nunca tocado. Tabla cuenta/cuota en [ESTADO-DT1.md](ESTADO-DT1.md).
- 🔥 **Cuota quemada GPU 0s/21600s y TPU 0s/72000s, reserved 0, en 8/8 cuentas** (fernandocarrerar, desintel, descargaintelectual, felipeoctavi0, eduardolicatero, miguelmartinez119, pabloalboreda, descargaintelectual7), saldo GPU 6h + TPU 20h c/u, refresh 2026-12-19; w/x/y-gpu QUEUED, Kaggle sigue sin ceder GPU.
- DT2 descarga: 3 barridos Y4+X28 rc=0 (16:53/17:03/17:13 MST), **cero descargas/duplicados** (SKIP anti-duplicado, 8 gpu QUEUED). Oleadas solo vía repush bajo lock, cero push directo.
- Verificado al cierre lectura propia: wav **894**, bytes **975,584,980**, RIFF **894/894**, markers 47, `.part` 0, espera 11, cero wav 0B.
- Cero cómputo en locales de Rubén, solo Kaggle, cero audios no-Kaggle, credenciales solo por ruta nunca impresas, nada en `/tmp`.
- Docs push con recibo: ver commit DT en git log (`ls-remote == HEAD` verificado al cierre; si egress timeoutea, relevo DU verifica sin duplicar).

Relevo DU: próximos COMPLETE entre los 6 X RUNNING, espera11, loops pid6242/6754 sin duplicar. Y solo queda gpu QUEUED.
