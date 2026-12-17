# Coordinador EE VOICEBOX SOLO KAGGLE — cierre 01:10 MST Dec 17

**Novedad real: mínima en Kaggle (X 14R→15R), NO audios nuevos.**

- Baseline ED: wav894, X14R+14Q+0C, Y fernandocarrerar 3C+gpu QUEUED, W21C+7Q, kmap 7ERROR, cuota 0s/0s 8/8, commit 8aac71b sin recibo.
- EE1 censo rc=0, 75/75 targets, quota_ok 8/8: W21C+7Q, X15R+13Q+0C (pabloalboreda x-cpu QUEUED→RUNNING), Y 3C+gpu QUEUED, kmap 7ERROR solo lectura intacto. Tabla cuota ESTADO-EE1.md: GPU 0s/21600s y TPU 0s/72000s en 8/8, saldo GPU 6h + TPU 20h c/u, refresh 2026-12-19; w/x/y-gpu QUEUED, Kaggle sigue sin ceder GPU.
- EE2 descarga: 3 barridos Y4+X28 rc=0 (00:53/01:01/01:06 MST), cero descargas/duplicados (SKIP anti-duplicado, 8 gpu QUEUED). Loops muertos por sigterm runtime; relanzados únicos vigilante pid4929 / repush pid4990 vivos al cierre, sin duplicar. Oleadas solo vía repush bajo lock.
- Verificado al cierre lectura propia 01:10 MST: wav894, bytes975,584,980, RIFF894/894, markers35, .part0, espera0, cero wav 0B.
- Cero cómputo en locales de Rubén, solo Kaggle, cero audios no-Kaggle, credenciales solo por ruta nunca valores, nada en /tmp.
- Docs push con recibo: ver commit EE en git log (ls-remote == HEAD verificado al cierre; si egress timeoutea, relevo EF verifica sin duplicar).

Relevo EF: próximos COMPLETE entre los 15 X RUNNING, loops pid4929/4990 sin duplicar. Y solo queda gpu QUEUED.
