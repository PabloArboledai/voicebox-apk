# Coordinador EH VOICEBOX SOLO KAGGLE — cierre 02:47 MST Dec 17

**Novedad real: SÍ en Kaggle (X 15R→20R, censo completo recuperado), NO audios nuevos.**

- Baseline EG: wav894, X15R+13Q+0C, Y fernandocarrerar 3C+gpu QUEUED, W21C+7Q, kmap 7ERROR, cuota 0s/0s 8/8, commit 5b0142d sin recibo, censo EG1 parcial 10/75.
- EH1 censo completo rc=0, 75/75, restantes_exc 0, quota_ok 8/8: W21C+7Q, X **20R+8Q+0C** (5 QUEUED→RUNNING vs EF1), Y 3C+gpu QUEUED, kmap 7ERROR solo lectura intacto. Hijo EH1 errored por restart tras completar datos; coordinador cerró ESTADO-EH1.md desde eh1-censo.json. Tabla cuota en ESTADO-EH1.md: GPU 0s/21600 y TPU 0s/72000 en 8/8, saldo GPU 6h + TPU 20h c/u, refresh 2026-12-19; w/x/y-gpu QUEUED, Kaggle sigue sin ceder GPU.
- EH2 descarga: 3 barridos Y4+X28 rc=0 (02:04/02:10/02:17 MST), cero descargas/duplicados (SKIP anti-duplicado, 8 gpu sin COMPLETE por egress en barridos). Oleadas solo vía repush bajo lock.
- Verificado al cierre lectura propia 02:47 MST: wav 894, bytes 975,584,980, RIFF 894/894, markers 35, .part 0, espera 0, cero wav 0B. Loops muertos por restart; relanzados únicos vigilante pid4785 / repush pid4788 vivos al cierre, sin duplicar.
- Cero cómputo en locales de Rubén, solo Kaggle, cero audios no-Kaggle, credenciales solo por ruta nunca valores, nada en /tmp.
- Docs: commit/push con recibo al cierre (ver git log; si egress timeoutea, relevo EI verifica ls-remote == HEAD sin duplicar).

Relevo EI: próximos COMPLETE entre los 20 X RUNNING, loops pid4785/4788 sin duplicar. Y solo queda gpu QUEUED.
