# Coordinador GG VOICEBOX SOLO KAGGLE — cierre 11:18 MST Dec 18 (relevo 10:50 MST)

**894 wav (sin netos nuevos, anti-duplicado). X 19 RUNNING + 8 QUEUED (7 x-gpu + descargaintelectual x-cpu2) + 1 COMPLETE descargado (desintel x-cpu, sha 12/12), 0 COMPLETE pendientes de descarga. 🔴 API Kaggle sigue sin responder: probe GG0 de una sola lectura timeout 120 s rc=124; 401/403 desde 15:48 UTC. Loops relanzados setsid únicos tras morir los de GF: vigilante pid23508, repush pid24942. Docs GF verificados en remoto `09307d7dcbf5adfb4b3b57850c61c45d66f623b1` (`gf-push-docs.log` ref_verified).**

- Relevo GF verificado GG: `ESTADO-GF.md` en disco y docs GF pusheados por API GitHub en commit `09307d7` con recibo (parent `7161d6bbc80c1ae32a9396242ba8a44cfb4b43a2`, ref_updated = ref_verified). Git local sigue roto: HEAD `e53fc02fadede72bbd22d36587f6df78bdc8b7e4` bad object y `git ls-remote` GG timeout 60 s rc=124 sin salida (`gg-lsremote.txt`); por eso el push de docs GG va por API GitHub, no git local.
- Loops: vigilante pid20287 / repush pid20290 vivos hasta ~18:09 UTC (vigilante CICLO 6 17:50:52, última línea 18:09:02 UTC rc=1; repush REPUSH 6 17:57:56 UTC PUSH_DONE 28 con SaveKernel 401 + GetKernelSessionStatus 403) y muertos al verificar 18:13 UTC; relanzados setsid únicos sin duplicar: vigilante pid23508 CICLO 0 18:18:10 UTC, repush pid24942 REPUSH 1 18:18:31 UTC (fence kaggle-testing 357). Sin DL nuevos desde desintel x-cpu 15:34:51 UTC.
- 🔴 API Kaggle: GG0 una sola lectura (`gg0-probe.py/.log/.json`, desintel/voicebox-x-cpu, credencial solo por ruta `~/.kaggle/`): timeout 120 s rc=124, sin respuesta. No se martilló más: sin censo SDK fresco ni relanzamiento de desintel x-cpu COMPLETE descargado; los kernels RUNNING/QUEUED en Kaggle no dependen de esta VM, lo bloqueado es descargar COMPLETE nuevos y relanzar. Siguiente medida: una lectura de prueba en el relevo; si responde, censo 75 y repush relanza desintel x-cpu; si persiste 401, revisar tokens por ruta `~/.kaggle/` (valores nunca en reporte).
- Censo GG1 efectivo sin API (`gg1-censo.py/.log/.json`): base gf1 efectivo (gd1 65/65 targets 15:41 UTC + desintel por vigilante + cuota desintel gc1). Efectivo sin cambio: W 21 COMPLETE + 7 QUEUED, X 19 RUNNING + 8 QUEUED + 1 COMPLETE, Y fernandocarrerar cpu/cpu2/tpu COMPLETE + gpu QUEUED; kmap 7 ERROR solo lectura intacto, nunca tocado/cancelado.
- Descarga/sha: barrido GG2 (`gg2-download.py/.log/.json`) 32 candidatos X28+Y4, 0 COMPLETE sin marker, 0 pendientes reales. Verificación GG3 propia (`gg3-verify.py/.log/.json`): sha256 contra `manifest-x.json` 12/12 OK en los 4 COMPLETE de la ventana GD (miguelmartinez119 x-cpu2, descargaintelectual7 x-tpu, descargaintelectual x-cpu2, desintel x-cpu marker presente), 18 wav por carpeta. Wav 894 en `audios/continuo-kaggle`, bytes 975,584,980, RIFF/WAVE 894/894, .part 0, markers 35, espera-descarga 1 (desintel-voicebox-x-cpu), cero wav de 0 bytes.
- Oleadas: W cerrada salvo gpu en cola (21C+7Q); X en curso (19R+8Q+1C descargado; repush relanza cada COMPLETE tras descarga del vigilante, bloqueado por API al cierre); Y solo gpu QUEUED (3C+1Q). Sin push directo a Kaggle fuera del repush existente bajo lock `kaggle-testing`.
- Cero cómputo en locales de Rubén, solo Kaggle, cero audios no-Kaggle, credenciales solo por ruta nunca valores, nada en /tmp.

| Cuenta | GPU usada | GPU saldo (SDK) | TPU usada | TPU saldo | Refresh | Fuente |
|---|---|---|---|---|---|---|
| fernandocarrerar | 0s | 21600s/21600s (6h) | 0s | 72000s/72000s (20h) | 2026-12-19 | gd1 15:41 UTC |
| desintel | 0s | 21600s/21600s (6h) | 0s | 72000s/72000s (20h) | 2026-12-19 | gc1 13:51 UTC (gd1 sin lectura) |
| descargaintelectual | 0s | 21600s/21600s (6h) | 0s | 72000s/72000s (20h) | 2026-12-19 | gd1 15:41 UTC |
| felipeoctavi0 | 0s | 21600s/21600s (6h) | 0s | 72000s/72000s (20h) | 2026-12-19 | gd1 15:41 UTC |
| eduardolicatero | 0s | 21600s/21600s (6h) | 0s | 72000s/72000s (20h) | 2026-12-19 | gd1 15:41 UTC |
| miguelmartinez119 | 0s | 21600s/21600s (6h) | 0s | 72000s/72000s (20h) | 2026-12-19 | gd1 15:41 UTC |
| pabloalboreda | 0s | 21600s/21600s (6h) | 0s | 72000s/72000s (20h) | 2026-12-19 | gd1 15:41 UTC |
| descargaintelectual7 | 0s | 21600s/21600s (6h) | 0s | 72000s/72000s (20h) | 2026-12-19 | gd1 15:41 UTC |

- Nota cuota: 8/8 cuentas, definición SDK (GPU total 21600s=6h, TPU 72000s=20h); usada=0, reserved=0. w/x/y-gpu QUEUED, Kaggle sigue sin ceder GPU; cuota 0 no es ahorro, es cola sin asignar. Sin lectura fresca GG por API caída; no se inventa.
- Docs: ESTADO-GG.md + gg0/gg1/gg2/gg3/gg4 scripts/logs/json + gg-lsremote.txt + gg-push-docs.py en este commit, push por API GitHub con recibo (hash en el reporte del coordinador).

Relevo GH: primero una sola lectura API Kaggle (401/403 desde 15:48 UTC + probes GF0/GG0 timeout 120 s); si responde, censo completo 75 y relanzar desintel x-cpu COMPLETE descargado vía repush. Próximos COMPLETE entre los 19 X RUNNING / 8 X QUEUED; 0 COMPLETE pendientes de descarga, loops vigilante pid23508 / repush pid24942 sin duplicar (si muertos, relanzar setsid únicos; log repush en `~/fc-repush.log`). Ojo: si un COMPLETE tiene 18 wav previos sin marker, dejar que el vigilante descargue y verificar sha manifest 12/12 antes de darlo por cerrado. Y solo queda gpu QUEUED. Git local sigue bad object e53fc02 y ls-remote timeout: docs por API GitHub.
