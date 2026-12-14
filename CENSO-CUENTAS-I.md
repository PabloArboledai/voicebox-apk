# I1 CENSO KAGGLE VOICEBOX — cuota/hueco índices 0–12
2026-12-11 18:52–19:05 MST, vía Lenovo malla (`mesh.py ssh lenovo`, almacén
`F:\kaggle-cluster\testing-accounts.json`, token solo variable transitoria,
sin valores en este documento). Solo lectura, cero pushes. VM socks5h :1080
timeout 60 s en quota idx0 → todo el censo por Lenovo (~1 s/llamada).
Scripts: `censo-i1-lenovo.py`, `censo-i1b-lenovo.py`, `censo-i1c-lenovo.py`,
`censo-i1d-lenovo.py` (copias en Lenovo `F:\voicebox-apk-egress\`).

## Veredicto
🟢 **7 cuentas reales utilizables (índices 0–6), todas GPU 30/30 h y TPU
20/20 h restantes, refresh 2026-12-19T00:00Z.**
🔴 **Cero cuentas extra con hueco en índices 7–12:** 7 es duplicado vivo de
pabloalboreda, 11/12 son duplicados con clave clásica muerta, y 8–10 son
emails con password de login sin token/key de API (no pusheables por CLI).
13 entradas = 7 cuentas + 1 duplicado vivo + 2 claves muertas + 3 sin API.

## Tabla censo (cuota ~18:57 MST, status voicebox ~19:00 MST)
| Idx | Username real | Auth que funciona | GPU rest. | TPU rest. | Refresh | Kernels voicebox batch/cpu/gpu | Hueco |
|---|---|---|---|---|---|---|---|
| 0 | desintel | 🟢 kgat + clásica | 30/30 h | 20/20 h | 2026-12-19Z | QUEUED/QUEUED/QUEUED | 🟠 en cola |
| 1 | descargaintelectual | 🟢 kgat + clásica | 30/30 h | 20/20 h | 2026-12-19Z | QUEUED/QUEUED/QUEUED | 🟠 en cola |
| 2 | felipeoctavi0 | 🟢 kgat + clásica | 30/30 h | 20/20 h | 2026-12-19Z | QUEUED/QUEUED/QUEUED | 🟠 en cola |
| 3 | eduardolicatero | 🟢 kgat + clásica | 30/30 h | 20/20 h | 2026-12-19Z | QUEUED/QUEUED/QUEUED | 🟠 en cola |
| 4 | miguelmartinez119 | 🟢 kgat + clásica | 30/30 h | 20/20 h | 2026-12-19Z | QUEUED/COMPLETE/QUEUED | 🟠 en cola |
| 5 | pabloalboreda | 🟢 kgat + clásica | 30/30 h | 20/20 h | 2026-12-19Z | QUEUED/QUEUED/QUEUED | 🟠 en cola |
| 6 | descargaintelectual7 | 🟢 kgat + clásica | 30/30 h | 20/20 h | 2026-12-19Z | QUEUED/QUEUED/QUEUED | 🟠 en cola |
| 7 | pabloalboreda (= idx5) | 🟢 username+key | 30/30 h (misma) | 20/20 h (misma) | 2026-12-19Z | QUEUED/QUEUED/QUEUED (los de idx5) | 🔴 duplicado, sin hueco nuevo |
| 8 | dolphin.anty.universal@gmail.com (username Kaggle desconocido) | 🔴 solo password login | ? | ? | ? | ? | 🔴 sin API, no pusheable CLI |
| 9 | librosinea@gmail.com (username Kaggle desconocido) | 🔴 solo password login | ? | ? | ? | ? | 🔴 sin API, no pusheable CLI |
| 10 | aprendeinea.mx@gmail.com (username Kaggle desconocido) | 🔴 solo password login | ? | ? | ? | ? | 🔴 sin API, no pusheable CLI |
| 11 | desintel (= idx0, clave muerta) | 🔴 key clásica rc=1 x2 | — (la de idx0) | — | — | — | 🔴 duplicado muerto |
| 12 | descargaintelectual (= idx1, clave muerta) | 🔴 key clásica rc=1 x2 | — (la de idx1) | — | — | — | 🔴 duplicado muerto |

## Evidencia / notas
- Cuota 0–6 confirmada por dos vías: kgat (`KAGGLE_API_TOKEN`) y clásica
  (`KAGGLE_USERNAME`+`KAGGLE_KEY` desde campo `first`/`key`), ambas rc=0,
  GPU usada 0.00 h en las 7. Semana nueva: refresh pasó a 2026-12-19.
- Hueco 0–6: ningún voicebox RUNNING a las ~19:00 MST; batch 7/7 QUEUED,
  server GPU 7/7 QUEUED, server CPU 6/7 QUEUED (miguelmartinez119 COMPLETE).
  Ojo cambio en vivo: descargaintelectual cpu estaba COMPLETE en H2 18:48 y
  en mi list ~18:57, y QUEUED a las ~19:00 (nueva versión pusheada por otro
  frente). Extra en cola: descargaintelectual7/kmap-gateway-qwen2-5-0-5b
  QUEUED. Resto de top-6 por cuenta: COMPLETE.
- Índices 8–10: password de 13–16 caracteres (login, no key 32-hex ni KGAT);
  con HOME aislado, `kaggle quota` rc=1 "Authentication required" en los 3.
  Para activarlos haría falta login web/OAuth y generar token API; su
  username/cuota/hueco reales no se pueden saber por CLI con lo que hay.
- Índices 11/12: key clásica 32-hex pero rc=1 "Authentication required" dos
  veces cada uno con HOME aislado, mientras las clásicas 0–7 sí dan rc=0 →
  claves revocadas/rotadas. Las cuentas reales desintel/descargaintelectual
  ya están cubiertas por índices 0/1.
- 🟡 **Trampa Lenovo para I3 y quien pushee con auth clásica:** el
  `C:\Users\Usuario\.kaggle` por defecto contiene `access_token`,
  `kaggle.json` y `profiles` de pabloalboreda y **pisa silenciosamente**
  `KAGGLE_USERNAME`/`KAGGLE_KEY` de entorno (mis pasadas v1/v1b: índices
  7–12 todos devolvían pabloalboreda). El kgat por entorno sí manda (0–6
  distintos verificados). Para auth clásica hay que aislar
  `HOME`/`USERPROFILE`/`KAGGLE_CONFIG_DIR` a una carpeta vacía en F: por
  cuenta, como en `censo-i1c-lenovo.py`; si no, se actúa como pabloalboreda
  creyendo ser otra cuenta.
- `kernels list --mine --page-size 10` no ordena por recencia (voicebox
  recientes no salen en top-10 de desintel/pabloalboreda): el hueco se midió
  con `kernels status` explícito por slug, no por la lista.
