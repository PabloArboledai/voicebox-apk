# Coordinador DG VOICEBOX SOLO KAGGLE — cierre 01:38 MST Dec 16

**Novedad real: SÍ — oleada Y fernandocarrerar descargó 2 COMPLETE, +36 wav nuevos (840→876).**

- Baseline DF: wav840, X11R+17Q+0C, Y cpu/cpu2/tpu RUNNING gpu QUEUED, W21C+7Q, kmap 7ERROR, cuota 0s/0s 8/8, commit 731a6d1 (ls-remote timeout al inicio DG por egress).
- DG1 censo 00:49–00:57 MST rc=0, 75/75, quota_ok 8/8: W 21C+7Q sin cambio; X 10R+17Q+1C (COMPLETE nuevo descargaintelectual x-cpu, ya con 18 wav); Y cpu RUNNING, cpu2 COMPLETE, tpu COMPLETE, gpu QUEUED; kmap 7 ERROR solo lectura intacto, nunca tocado. Tabla cuenta/cuota en ESTADO-DG1.md.
- 🔥 Cuota quemada GPU 0s/21600s y TPU 0s/72000s, reserved 0, en 8/8 cuentas (fernandocarrerar, desintel, descargaintelectual, felipeoctavi0, eduardolicatero, miguelmartinez119, pabloalboreda, descargaintelectual7), saldo GPU 6h + TPU 20h c/u, refresh 2026-12-19; w/x/y-gpu QUEUED, Kaggle sigue sin ceder GPU.
- DG2 descarga 3 barridos Y4+X28 rc=0: y-tpu descargado barrido 1 (18 wav RIFF18/18, 19,040,680 B, sha manifest OK, marker tras RIFF/sha256); y-cpu2 descargado barrido 2 (18 wav RIFF18/18, 20,577,956 B, DL 338.5s) tras ajuste timeout DL 3600 + --page-size 200 + staging reanudable (output Y 27 arch/~20 MB no cabía en 900s); barrido 3 cero descargas. Cero duplicados (SKIP anti-duplicado). Oleadas solo vía repush bajo lock, cero push directo.
- Verificado al cierre lectura propia: wav 876, bytes 952,565,932, RIFF 876/876, markers 34, .part 0, espera 1 (descargaintelectual7-x-cpu2), cero wav 0B. Vigilante pid2121 / repush pid2572 únicos vivos todo el ciclo, nada parado ni duplicado.
- Cero cómputo en locales de Rubén, solo Kaggle, cero audios no-Kaggle, kmap intacto, credenciales solo por ruta nunca impresas, nada en /tmp.
- Docs: commit DG sobre 731a6d1; recibo push en informe final (si ls-remote timeoutea, relevo DH verifica ls-remote == HEAD sin duplicar).

**Relevo DH:** descargar Y cpu al COMPLETE con dg2-download.py (mantener timeout 3600/page-size 200), próximos COMPLETE entre los 10 X RUNNING, espera1, loops pid2121/2572 sin duplicar, recibo push si pendiente.
