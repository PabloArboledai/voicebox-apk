# Coordinador EQ VOICEBOX SOLO KAGGLE — cierre 14:17 MST Dec 17

**Avance Kaggle: X pasó de 16R+12Q (EP) a 21R+7Q — los 5 x-cpu/x-tpu en cola arrancaron; solo quedan en cola los 7 x-gpu. Sin COMPLETE X nuevo, sin audios nuevos (894 wav).**

- Relevo EP (894 wav X16R): HEAD local `aeec8bd7b7e05ac4ce1ac1cbbf8e24128c400f8c` (lectura plana de `.git/refs/heads/main`). Recibo SIN verificar en EQ: `git ls-remote` desde fuera del repo timeout 240 s rc=124 (egress lento) y API GitHub sin auth 403 rate-limit; sin duplicar push de EP. Relevo ER verifica recibo aeec8bd sin duplicar.
- Loops vigilante pid12205 / repush pid12207 vivos únicos al relevo y al cierre (elapsed 3h05m), sin duplicar ni relanzar. Oleadas solo vía repush bajo lock: REPUSH 7 13:27, REPUSH 8 13:49 y REPUSH 9 14:10 MST, las tres PUSH_DONE 28 con 28/28 SKIP queued/running (21 RUNNING + 7 gpu en cola), cero push nuevo.
- Censo EQ propio rc=0, 75/75 targets (W28+X28+Y4+kmap7+cuota8), quota_ok 8/8, 1155.2 s (`~/workspace/voicebox-eq-2026-12-17/eq-censo.py/.json/.log`, CLI Kaggle solo lectura): W 21 COMPLETE + 7 QUEUED (w-gpu); X 21 RUNNING (x-cpu/x-cpu2/x-tpu 7/7 cuentas) + 7 QUEUED (x-gpu) + 0 COMPLETE; Y fernandocarrerar cpu/cpu2/tpu COMPLETE, gpu QUEUED; kmap 7 ERROR solo lectura intacto, nunca tocado/cancelado.
- Descarga X COMPLETE: ningún X COMPLETE en EQ, cero descargas/duplicados, espera 0. Verificado lectura propia: wav 894 en `audios/continuo-kaggle`, bytes 975,584,980, RIFF 894/894, .part 0, cero wav 0B — idéntico a EP.
- Cero cómputo en locales de Rubén, solo Kaggle, cero audios no-Kaggle, credenciales solo por ruta nunca valores, nada en /tmp.

| Cuenta | GPU usada | GPU saldo (CLI) | TPU usada | TPU saldo | Refresh |
|---|---|---|---|---|---|
| fernandocarrerar | 0.00h | 30.00h/30.00h | 0.00h | 20.00h/20.00h | 2026-12-19 |
| desintel | 0.00h | 30.00h/30.00h | 0.00h | 20.00h/20.00h | 2026-12-19 |
| descargaintelectual | 0.00h | 30.00h/30.00h | 0.00h | 20.00h/20.00h | 2026-12-19 |
| felipeoctavi0 | 0.00h | 30.00h/30.00h | 0.00h | 20.00h/20.00h | 2026-12-19 |
| eduardolicatero | 0.00h | 30.00h/30.00h | 0.00h | 20.00h/20.00h | 2026-12-19 |
| miguelmartinez119 | 0.00h | 30.00h/30.00h | 0.00h | 20.00h/20.00h | 2026-12-19 |
| pabloalboreda | 0.00h | 30.00h/30.00h | 0.00h | 20.00h/20.00h | 2026-12-19 |
| descargaintelectual7 | 0.00h | 30.00h/30.00h | 0.00h | 20.00h/20.00h | 2026-12-19 |

- Nota cuota: definición CLI `kaggle quota` (GPU total 30h) difiere de la del censo EP vía SDK (GPU total 21600s=6h); en ambas usada=0 en 8/8. No sumar definiciones. w/x/y-gpu QUEUED, Kaggle sigue sin ceder GPU.
- Docs push con recibo: PENDIENTE en EQ — este ESTADO-EQ.md quedó escrito en el repo sin commit/push (egress GitHub timeout/403 y aviso de riesgo de ejecución sobre correr git dentro del repo; requiere aprobación explícita para git en el repo). Relevo ER: commit+push docs con recibo ls-remote==HEAD sin duplicar aeec8bd.

Relevo ER: próximos COMPLETE entre los 21 X RUNNING / 7 X QUEUED (gpu), espera0, loops pid12205/12207 sin duplicar. Y solo queda gpu QUEUED.
