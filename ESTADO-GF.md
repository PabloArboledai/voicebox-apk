# Coordinador GF VOICEBOX SOLO KAGGLE — cierre 10:36 MST Dec 18

**894 wav (sin netos nuevos, anti-duplicado). X 19 RUNNING + 8 QUEUED (7 x-gpu + descargaintelectual x-cpu2) + 1 COMPLETE descargado (desintel x-cpu, sha 12/12), 0 COMPLETE pendientes de descarga. 🔴 API Kaggle sigue sin responder: probe GF0 de una sola lectura timeout 120 s rc=124; 401/403 desde 15:48 UTC. Loops vivos sin duplicar: vigilante pid20287, repush pid20290. Docs GE verificados en remoto `7161d6bbc80c1ae32a9396242ba8a44cfb4b43a2` (`ge-push-docs.log` ref_verified + `gf-lsremote.txt`).**

- Relevo GE verificado GF: `ESTADO-GE.md` en disco y docs GD+GE pusheados por API GitHub en commit `7161d6b` con recibo (parent `683b1666f369ae9024ff28a47dd53b1bd3100ece`, ref_updated = ref_verified). Git local sigue roto: HEAD `e53fc02fadede72bbd22d36587f6df78bdc8b7e4` bad object (patrón push por API); por eso el push de docs GF va por API GitHub, no git local.
- Loops: vigilante pid20287 y repush pid20290 vivos al cierre GF (93 min, sin duplicados). Vigilante CICLO 3 17:02:25 / CICLO 4 17:18:47 / CICLO 5 17:34:09 UTC, líneas rc=1 (~25–40 s/lectura); repush `~/fc-repush.log` último ciclo PUSH_DONE 28 a las 17:16:13 UTC con SaveKernel 401 + GetKernelSessionStatus 403 en las 7 testing. Sin DL nuevos desde desintel x-cpu 15:34:51 UTC.
- 🔴 API Kaggle: GF0 una sola lectura (`gf0-probe.py/.log/.json`, desintel/voicebox-x-cpu, credencial solo por ruta `~/.kaggle/`): timeout 120 s rc=124, sin respuesta. No se martilló más: sin censo SDK fresco ni relanzamiento de desintel x-cpu COMPLETE descargado; los kernels RUNNING/QUEUED en Kaggle no dependen de esta VM, lo bloqueado es descargar COMPLETE nuevos y relanzar. Siguiente medida: una lectura de prueba en el relevo; si responde, censo 75 y repush relanza desintel x-cpu; si persiste 401, revisar tokens por ruta `~/.kaggle/` (valores nunca en reporte).
- Censo GF1 efectivo sin API (`gf1-censo.py/.log/.json`): base ge1 efectivo (gd1 65/65 targets 15:41 UTC + desintel por vigilante + cuota desintel gc1). Efectivo sin cambio: W 21 COMPLETE + 7 QUEUED, X 19 RUNNING + 8 QUEUED + 1 COMPLETE, Y fernandocarrerar cpu/cpu2/tpu COMPLETE + gpu QUEUED; kmap 7 ERROR solo lectura intacto, nunca tocado/cancelado.
- Descarga/sha: barrido GF2 (`gf2-download.py/.log/.json`) 32 candidatos X28+Y4, 0 COMPLETE sin marker, 0 pendientes reales. Verificación GF3 propia (`gf3-verify.py/.log/.json`): sha256 contra `manifest-x.json` 12/12 OK en los 4 COMPLETE de la ventana GD (miguelmartinez119 x-cpu2, descargaintelectual7 x-tpu, descargaintelectual x-cpu2, desintel x-cpu marker presente), 18 wav por carpeta. Wav 894 en `audios/continuo-kaggle`, bytes 975,584,980, RIFF/WAVE 894/894, .part 0, markers 35, espera-descarga 1 (desintel-voicebox-x-cpu), cero wav de 0 bytes.
- Oleadas: W cerrada salvo gpu en cola (21C+7Q); X en curso (19R+8Q+1C descargado; repush relanza cada COMPLETE tras descarga del vigilante, bloqueado por API al cierre); Y solo gpu QUEUED (3C+1Q). Sin push directo a Kaggle fuera del repush existente bajo lock `kaggle-testing`.
- Cero cómputo en locales de Rubén, solo Kaggle, cero audios no-Kaggle, credenciales solo por ruta nunca valores, nada en /tmp.

| Cuenta | GPU usada | GPU saldo (SDK) | TPU usada | TPU saldo | Refresh | Fuente |
|---|---|---|---|---|---|---|
| fernandocarrerar | 0s | 21600s/21600s (6h) | 0s | 72000s/72000s (20h) | 2026-12-19 | gd1 15:41 UTC |
| desintel | 0s | 21600s/21600s (6h) | 0s | 72000s/72000s (20h) | 2026-12-19 | gc1 13:51 UTC (gd1 sin lectura) |
| descargaintelectual | 0s | 21600s/21600s (6h) | 0s | 72000s/72000s (20h) | 2026-12-19 | gd1 15:41 UTC |
| felipeoctavi0 | 0s | 21600s/21600s (6h) | 0s | 72000s/72000s (20h) | 2026-12-19 | gd1 15:41 UTC |
| eduardolicatero | 0s | 21600s/21600s (6h) | 0s | 72000s/21600s (20h) | 2026-12-19 | gd1 15:41 UTC |
| miguelmartinez119 | 0s | 21600s/21600s (6h) | 0s | 72000s/72000s (20h) | 2026-12-19 | gd1 15:41 UTC |
| pabloalboreda | 0s | 21600s/21600s (6h) | 0s | 72000s/21600s (20h) | 2026-12-19 | gd1 15:41 UTC |
| descargaintelectual7 | 0s | 21600s/21600s (6h) | 0s | 72000s/21600s (20h) | 2026-12-19 | gd1 15:41 UTC |

- Nota cuota: 8/8 cuentas, definición SDK (GPU total 21600s=6h, TPU 72000s=20h); usada=0, reserved=0. w/x/y-gpu QUEUED, Kaggle sigue sin ceder GPU; cuota 0 no es ahorro, es cola sin asignar. Sin lectura fresca GF por API caída; no se inventa.
- Docs: ESTADO-GF.md + gf0/gf1/gf2/gf3/gf4 scripts/logs/json + gf-lsremote.txt + gf-push-docs.py en este commit, push por API GitHub con recibo (hash en el reporte del coordinador).

Relevo GG: primero una sola lectura API Kaggle (401/403 desde 15:48 UTC + probe GF0 timeout 120 s); si responde, censo completo 75 y relanzar desintel x-cpu COMPLETE descargado vía repush. Próximos COMPLETE entre los 19 X RUNNING / 8 X QUEUED; 0 COMPLETE pendientes de descarga, loops vigilante pid20287 / repush pid20290 sin duplicar (si muertos, relanzar setsid únicos; log repush en `~/fc-repush.log`). Ojo: si un COMPLETE tiene 18 wav previos sin marker, dejar que el vigilante descargue y verificar sha manifest 12/12 antes de darlo por cerrado. Y solo queda gpu QUEUED. Git local sigue bad object e53fc02: docs por API GitHub.
