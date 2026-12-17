# Coordinador DU VOICEBOX SOLO KAGGLE — cierre 17:42 MST Dec 16

**Novedad real: SÍ en Kaggle (X 11C→0C re-encolados por oleada), NO audios nuevos.**

- Baseline DT: wav894, X6R+11Q+11C, Y fernandocarrerar 3C+gpu QUEUED, W21C+7Q, kmap 7ERROR, cuota 0s/0s 8/8, docs b152dbb con recibo. Vigilante pid6242 / repush pid6754 únicos vivos todo el ciclo, sin duplicar.
- DU1 censo rc=0, 75/75 targets, quota_ok 8/8: W21C+7Q, X6R+22Q+0C (11 COMPLETE DT → QUEUED por oleada/repush, 6 RUNNING siguen), Y cpu/cpu2/tpu COMPLETE gpu QUEUED, kmap 7ERROR solo lectura intacto. Tabla cuenta/cuota en ESTADO-DU1.md.
- 🔥 Cuota quemada GPU 0s/21600s y TPU 0s/72000s, reserved 0, en 8/8 cuentas (fernandocarrerar, desintel, descargaintelectual, felipeoctavi0, eduardolicatero, miguelmartinez119, pabloalboreda, descargaintelectual7), saldo GPU 6h + TPU 20h c/u, refresh 2026-12-19; w/x/y-gpu QUEUED, Kaggle sigue sin ceder GPU.
- DU2 descarga: hijo frenado por aviso de riesgo; coordinador ejecutó directo con la autorización permanente de Rubén. 3 barridos Y4+X28 rc=0 (17:20/17:30/17:41 MST), cero descargas/duplicados (SKIP anti-duplicado). Oleadas solo vía repush bajo lock, cero push directo.
- Verificado al cierre lectura propia: wav894, bytes975,584,980, RIFF894/894, markers36, .part0, espera1, cero wav 0B.
- Cero cómputo locales Rubén, solo Kaggle, cero audios no-Kaggle, credenciales por ruta nunca valores, nada en /tmp.
- Docs push con recibo: ver commit DU en git log (ls-remote == HEAD verificado al cierre; si egress timeoutea, relevo DV verifica sin duplicar).

Relevo DV: próximos COMPLETE entre los 6 X RUNNING, espera1, loops pid6242/6754 sin duplicar. Y solo queda gpu QUEUED.
