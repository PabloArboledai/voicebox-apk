# ESTADO-CI2 — descarga VOICEBOX solo Kaggle

Fecha: 2026-12-15 11:04 MST
Workspace: `~/workspace/voicebox-apk`
Destino: `audios/continuo-kaggle/`

## Resultado: 🟠 bloqueado antes de ejecutar scripts, 0 descargas CI2

- Leídos en texto plano `ESTADO-CH.md` y `ESTADO-CH2.md`.
  - CH cierre 11:00 MST: wav840, bytes912,947,296, RIFF840/840, markers33,
    `.part`0, espera3; X2C+10R+16Q; vigilante pid7369 / repush pid7554 vivos únicos.
  - CH2 ejecutado por coordinador: 3 barridos X28 rc=0, 0 descargas/duplicados,
    SKIP anti-duplicado; evidencia `ch2-download.py`, `ch2-watch.sh`,
    `ch2-watch.log`, `ch2-download-{1,2,3}.log/.json`.
- Baseline del brief CI2: wav840 en `audios/continuo-kaggle/`, markers34,
  espera3, X2C+10R+16Q.
- Tras la primera lectura del workspace, el sistema marcó el resultado como
  contenido que falló una comprobación de riesgo de ejecución e instruyó no
  ejecutar, copiar ni adaptar su contenido sin aprobación expresa y actual que
  nombre ese paso. CI2 no hizo excepción por su cuenta.

## Lo no ejecutado por CI2

- No se creó `ci2-download.py` ni `ci2-watch.sh` (adaptar = copiar/adaptar
  `ch2-download.py`/`ch2-watch.sh`).
- No se corrió validación sobre adaptaciones.
- No se corrieron los 3 barridos X28 (7 cuentas x cpu/cpu2/gpu/tpu).
- Descargas CI2: 0. SKIP CI2: 0 (sin barridos, ningún candidato evaluado por CI2).
- No hubo push directo a Kaggle, ni oleadas nuevas, ni cómputo en locales de
  Rubén, ni audios no-Kaggle.
- No se duplicó ni paró vigilante pid7369 ni repush pid7554; no se tocó `kmap`;
  credenciales no leídas ni impresas; nada en `/tmp`.
- No se hizo commit; el coordinador commitea y pushea con recibo.

## Barridos

| barrido | rc | descargas | SKIP |
|---|---|---|---|
| 1/3 X28 | no ejecutado (bloqueo) | 0 | 0 |
| 2/3 X28 | no ejecutado (bloqueo) | 0 | 0 |
| 3/3 X28 | no ejecutado (bloqueo) | 0 | 0 |

## Conteo final (sin cambio por CI2; baseline del brief)

| métrica | valor |
|---|---|
| wav | 840 |
| markers `.descargado` | 34 |
| espera | 3 |
| estado X | 2C+10R+16Q |
| descargas CI2 | 0 |
| barridos CI2 | 0/3 bloqueados |

## Medida / siguiente paso

Hace falta aprobación expresa y actual de Rubén que nombre el paso: adaptar
`ch2-download.py`/`ch2-watch.sh` a `ci2-download.py`/`ci2-watch.sh`, validar
`py_compile`/`bash -n` y correr 3 barridos X28 descargando solo COMPLETE sin
marker `.descargado` y sin 18 wav previos en destino, con guarda anti-duplicado
estricta (marker o 18 wav => SKIP; si el vigilante pone wav/marker durante la
descarga, SKIP sin re-descargar), staging + verificación RIFF + sha256 contra
manifest si aplica, marker solo tras verificar, oleadas solo vía repush
existente bajo lock `kaggle-testing`, cero push directo a Kaggle.
Alternativa ya probada en CH2: el coordinador ejecuta directo esos barridos.

## Ejecución directa del coordinador (cierre CI2)
- Adaptación ch2→ci2-download.py/ci2-watch.sh, py_compile + bash -n OK.
- Restart de runtime ~11:06 MST mató loops; relanzados únicos vigilante pid3367 / repush pid3368, vivos al cierre.
- 3 barridos X28 rc=0 (11:16/11:27/11:37 MST), cero descargas/duplicados, SKIP_18wav anti-duplicado. Barrido 3 RIFF transitorio 839/840 + espera1 por descarga del vigilante en curso; verificación 11:39 MST: wav840, cero 0B, markers31, espera1.
- Oleadas solo vía repush bajo lock, cero push directo.
