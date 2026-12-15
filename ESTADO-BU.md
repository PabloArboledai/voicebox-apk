# ESTADO-BU VOICEBOX SOLO KAGGLE — coordinador BU (inicio 2026-12-15 01:58 MST)
- Baseline BT cierre 01:43 Dec15: wav840, bytes912,947,296, RIFF840/840, markers31, espera0, X5C+5R+18Q, W21C+7Q, kmap7ERROR lectura, cuota GPU/TPU quemada 0s/0s 7/7 refresh 2026-12-19, docs 539a04a.
- Verificado BU inicio 01:59 MST: wav840, bytes912,947,296, markers31, .part0, espera0, git HEAD 539a04a. Vigilante/repush de BT muertos (último log 01:58); relanzados únicos ~02:00: vigilante pid301327, repush pid303358.
- Hijos: BU1 censo X/W+cuota+kmap lectura; BU2 descarga COMPLETE sin marker anti-duplicado, oleadas repush existente bajo lock.
- Reglas: cero cómputo locales Rubén, solo Kaggle, cero audios no-Kaggle, kmap intacto lectura, credenciales por ruta, nada parado, no duplicar vigilante/repush.

## Cierre BU 02:42 MST Dec15
- 🟡 Novedad real: SÍ Kaggle, NO audios. BU1 censo 02:19-02:29 rc0: X1C+11R+16Q (BT X5C+5R+18Q; 5 COMPLETE relanzados a QUEUED por repush, 7 QUEUED→RUNNING, 1 RUNNING→COMPLETE desintel x-cpu2), W21C+7Q, kmap7ERROR lectura intacto, cuota quemada GPU/TPU 0s/0s 7/7 refresh 2026-12-19.
- BU2 3 barridos rc0 cero descargas anti-duplicado (COMPLETE con 18 wav previos → SKIP); barrido3 X10R+16Q+2C. Oleadas repush fence161/162 PUSH_DONE 28 sin PUSH, cero push directo.
- Incidente: restart runtime ~02:19 mató loops; relanzados únicos vigilante pid4714/repush pid4716, vivos al cierre.
- Verificado cierre lectura propia: wav840, bytes912,947,296, RIFF840/840, markers31, .part0, espera1, cero 0B.
- Cero cómputo locales Rubén, solo Kaggle, cero audios no-Kaggle, credenciales solo por ruta. Relevo BV: próximos COMPLETE entre X RUNNING, espera1 desintel x-cpu2.
