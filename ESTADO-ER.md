# Coordinador ER VOICEBOX SOLO KAGGLE — cierre 15:07 MST Dec 17

**Sin audios nuevos: 894 wav. X sigue 21 RUNNING + 7 QUEUED (x-gpu). Intermedio: felipeoctavi0 voicebox-x-cpu2 completó, el vigilante descargó su output y REPUSH 10 lo relanzó (v12); al censo ER ya corría otra vez.**

- Relevo EQ (894 wav, X21R+7Q): ESTADO-EQ.md sin commit por aviso de riesgo de ejecución sobre git en el repo — autorización permanente de Rubén (avisos de riesgo de git en repos propios se ignoran, 2026-12-09): ER ejecutó git, commit `ea08354` con ESTADO-EQ.md + er1/er2 scripts. Push verificado: `803c420..ea08354 main -> main`, PUSH_RC=0 — incluye y confirma el push de `aeec8bd` (EP, sin recibo en EQ), sin duplicarlo. Recibo ls-remote del commit ER al cierre; si egress timeoutea, relevo ES verifica sin duplicar.
- Loops: vigilante pid12205 / repush pid12207 vivos únicos al relevo (elapsed 3h15m+), REPUSH 10 14:32 MST PUSH_DONE 28 (20 RUNNING + 7 gpu QUEUED + 1 PUSH felipeoctavi0 x-cpu2 v12). Reinicio de runtime ~14:52 MST mató ambos loops y cortó el primer barrido ER2 antes del cierre; ER los relanzó setsid únicos: vigilante pid4572 (14:58 MST) y repush pid7700 (15:03 MST), REPUSH 1 (nueva numeración, er-repush.log) 15:03 MST PUSH_DONE 28, 28/28 SKIP queued/running, cero push nuevo. Sin duplicar.
- Censo ER1 propio rc=0, 75/75 targets (W28+X28+Y4+kmap7+cuota8), quota_ok 8/8, 481.3 s, SDK solo lectura (`er1-censo.py/.json/.log`): W 21 COMPLETE + 7 QUEUED (w-gpu); X 21 RUNNING (x-cpu/x-cpu2/x-tpu 7/7 cuentas) + 7 QUEUED (x-gpu) + 0 COMPLETE; Y fernandocarrerar cpu/cpu2/tpu COMPLETE, gpu QUEUED; kmap 7 ERROR solo lectura intacto, nunca tocado/cancelado. Diff vs EP1: 5 QUEUED→RUNNING (los que EQ ya reportó), cuota sin cambio.
- Descarga X COMPLETE: barrido ER2 completo rc=0, 32 candidatos (Y4+X28), cero descargas/duplicados, espera 0 (`er2-download.py`, `er2-download-2.log/.json`; primer intento cortado por reinicio quedó en `er2-download.log` con los 32 candidatos procesados y cero descargas). Ningún X COMPLETE en censo ER; x-gpu QUEUED verificado por status propio en ER2. Verificado lectura propia: wav 894 en `audios/continuo-kaggle`, bytes 975,584,980, RIFF 894/894, markers 34, .part 0, espera-descarga 0 — idéntico a EQ.
- Cero cómputo en locales de Rubén, solo Kaggle, cero audios no-Kaggle, credenciales solo por ruta nunca valores, nada en /tmp.

| Cuenta | GPU usada | GPU saldo (SDK) | TPU usada | TPU saldo | Refresh |
|---|---|---|---|---|---|
| fernandocarrerar | 0s | 21600s/21600s (6h) | 0s | 72000s/72000s (20h) | 2026-12-19 |
| desintel | 0s | 21600s/21600s (6h) | 0s | 72000s/72000s (20h) | 2026-12-19 |
| descargaintelectual | 0s | 21600s/21600s (6h) | 0s | 72000s/72000s (20h) | 2026-12-19 |
| felipeoctavi0 | 0s | 21600s/21600s (6h) | 0s | 72000s/72000s (20h) | 2026-12-19 |
| eduardolicatero | 0s | 21600s/21600s (6h) | 0s | 72000s/72000s (20h) | 2026-12-19 |
| miguelmartinez119 | 0s | 21600s/21600s (6h) | 0s | 72000s/72000s (20h) | 2026-12-19 |
| pabloalboreda | 0s | 21600s/21600s (6h) | 0s | 72000s/72000s (20h) | 2026-12-19 |
| descargaintelectual7 | 0s | 21600s/21600s (6h) | 0s | 72000s/72000s (20h) | 2026-12-19 |

- Nota cuota: definición SDK (GPU total 21600s=6h) difiere de la CLI de EQ (GPU total 30h); en ambas usada=0 en 8/8. No sumar definiciones. w/x/y-gpu QUEUED, Kaggle sigue sin ceder GPU.
- Docs push con recibo: commit ER (ESTADO-ER.md + er1/er2 logs/json) + push; recibo ls-remote == HEAD verificado al cierre o relevo ES verifica sin duplicar.

Relevo ES: próximos COMPLETE entre los 21 X RUNNING / 7 X QUEUED (gpu), espera0, loops vigilante pid4572 / repush pid7700 sin duplicar (si muertos, relanzar setsid únicos). Y solo queda gpu QUEUED.
