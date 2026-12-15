# CM3 CENSO TOTAL KAGGLE — en curso
- Inicio 2026-12-15 14:10 MST (orden Rubén: hay muchas cuentas con saldo, no solo 7 Voicebox).
- Alcance: TODOS los almacenes disponibles en VM (cero locales Rubén), solo nombres/rutas, NUNCA valores de credenciales. Cuota GPU/TPU real usada/reservada/total/refresh por cuenta distinta vía SDK, credencial transitoria en memoria (patrón cm1/cl1). Nada en /tmp, no tocar kmap, no parar nada.
- Avance 14:11 MST: cm1-censo.py revisado (kgat índices 0-6, get_accelerator_quota_statistics); CENSO-CUENTAS-I.md revisado (13 entradas, 7 utilizables al 11 dic). Buscando almacenes: ~/.kaggle, sops, CREDENTIALS_DB, skills, docs LLAVES.
- Avance ~14:13 MST: `~/.kaggle/kaggle.json` = principal fernandocarrerar (campos username/key). `testing-accounts.json` = 13 entradas: idx0-5 solo first(32hex)+kgat (sin username en archivo; orden conocido desintel/descargaintelectual/felipeoctavi0/eduardolicatero/miguelmartinez119/pabloalboreda), idx6 descargaintelectual7 (username+key+kgat), idx7 pabloalboreda (username+key, duplicado idx5), idx8-10 tres gmail (username+password login, sin API), idx11 desintel / idx12 descargaintelectual (username+key, duplicados con clave muerta según CENSO-I). Skills kaggle-lab/controls: solo principal + 7 testing, sin cuentas extra. Sops (16 copias worktrees): secciones kaggle_main + kaggle_testing.accounts (7 kgat + resto), sin sección Kaggle extra a nivel claves. Pendiente: CREDENTIALS_DB (nombres/rutas), otros almacenes por ruta, descifrar sops solo para comparar usernames/igualdad sin imprimir valores, y cuota en vivo de cada cuenta distinta + uso actual.
- Avance ~14:15 MST: CREDENTIALS_DB sin entradas Kaggle. Réplicas (llaves/privado/kaggle, .aws-migracion-replica/secrets-staging, .rescate mat-test/.kaggle) idénticas al almacén vivo (igualdad campo a campo, sin valores). Sops monorepo/hotfix/llaves: kaggle_main=fernandocarrerar + kaggle_testing 13 idénticas. ~/.config/kaggle vacío. **Universo distinto: 8 cuentas con API (principal + 7 kgat) + 3 gmail sin API + 3 entradas clásicas duplicadas.** Lanzando `cm3-censo-total.py`: cuota de las 14 entradas (principal+13) + kernels propios recientes (group=my) de principal+7, paralelo 11, solo lectura.
- Avance ~14:18 MST: cuota en vivo 14/14 entradas medidas (130 s): **9 OK** (principal + 7 kgat + duplicado idx7 pabloalboreda clásica), todas GPU usada 0s/reservada 0s/total 21600s (6 h), TPU 0s/0s/72000s (20 h), refresh 2026-12-19T00:00Z. **5 con 401**: idx11 desintel e idx12 descargaintelectual (claves clásicas muertas, confirma CENSO-I) y 3 gmail idx8-10 (password login, sin API). List kernels falló por tipo enum `group`; corregido a PROFILE+user con resume de quotas, relanzando solo uso actual.

## Resultado final CM3 (~14:20 MST, cuota medida 14:16–14:18 MST)
🟢 **8 cuentas Kaggle distintas con API y saldo completo** (principal + 7 Voicebox): GPU usada 0/reservada 0 de 6 h y TPU 0/0 de 20 h en las 8, refresh 2026-12-19T00:00Z. **Saldo total medido: GPU 48 h, TPU 160 h.**
🟡 No hay más cuentas en ningún almacén de la VM: sops, CREDENTIALS_DB (sin Kaggle), réplicas llaves/aws-migración/rescate, skills y docs contienen exactamente las mismas. Si hay más cuentas con saldo, no están en estos almacenes (cero locales Rubén: no se revisaron Lenovo/HP/ThinkPad). Única bolsa extra potencial: 3 gmail idx8–10 sin token API (401 hoy; haría falta login web y generar token para saber username/cuota).
🟡 Ojo: total GPU medido hoy = 21600 s (6 h/cuenta), no las 30 h del 11 dic (CENSO-I/LLAVES) — igual en cm1 hoy; es el total que devuelve la API ahora.

| Cuenta | Auth / origen | GPU usada/reservada/total | TPU usada/reservada/total | Refresh | Uso actual (kernels recientes por fecha de corrida) |
|---|---|---|---|---|---|
| fernandocarrerar (principal) | clásica `~/.kaggle/kaggle.json` | 0s/0s/21600s (6 h) | 0s/0s/72000s (20 h) | 2026-12-19Z | Sin uso Voicebox; recientes kmap-gateway (solo listado, no tocado), f1-openclaw-1, f1-omniroute-1; última corrida 2026-12-07 |
| desintel | kgat testing[0] | 0s/0s/21600s | 0s/0s/72000s | 2026-12-19Z | voicebox-x-tpu/cpu2/cpu, última corrida 2026-12-15 11:54 MST |
| descargaintelectual | kgat testing[1] | 0s/0s/21600s | 0s/0s/72000s | 2026-12-19Z | voicebox-x-cpu2/cpu/tpu, última 05:18 MST |
| felipeoctavi0 | kgat testing[2] | 0s/0s/21600s | 0s/0s/72000s | 2026-12-19Z | voicebox-x-tpu/cpu2/cpu, última 02:53 MST |
| eduardolicatero | kgat testing[3] | 0s/0s/21600s | 0s/0s/72000s | 2026-12-19Z | voicebox-x-cpu2/tpu/cpu, última 11:55 MST |
| miguelmartinez119 | kgat testing[4] | 0s/0s/21600s | 0s/0s/72000s | 2026-12-19Z | voicebox-x-cpu2/cpu/tpu, última 05:17 MST |
| pabloalboreda | kgat testing[5] (+ clásica viva testing[7], misma cuenta) | 0s/0s/21600s | 0s/0s/72000s | 2026-12-19Z | voicebox-x-cpu/cpu2/tpu, última 11:27 MST |
| descargaintelectual7 | kgat testing[6] | 0s/0s/21600s | 0s/0s/72000s | 2026-12-19Z | voicebox-x-cpu/cpu2/tpu, última 13:49 MST |
| desintel (testing[11]) | clásica duplicada | 🔴 401 clave muerta | — | — | misma cuenta que testing[0], sin saldo nuevo |
| descargaintelectual (testing[12]) | clásica duplicada | 🔴 401 clave muerta | — | — | misma cuenta que testing[1], sin saldo nuevo |
| dolphin.anty.universal@gmail.com (testing[8]) | password login, sin API | 🔴 401, cuota desconocida | ? | ? | username Kaggle desconocido |
| librosinea@gmail.com (testing[9]) | password login, sin API | 🔴 401, cuota desconocida | ? | ? | username Kaggle desconocido |
| aprendeinea.mx@gmail.com (testing[10]) | password login, sin API | 🔴 401, cuota desconocida | ? | ? | username Kaggle desconocido |

## Almacenes revisados (solo nombres/rutas, cero valores)
- `~/.kaggle/kaggle.json` (principal) y `~/.kaggle/testing-accounts.json` (13: idx0–5 first+kgat sin username en archivo, orden por skill/docs; idx6 descargaintelectual7; idx7 pabloalboreda clásica; idx8–10 gmail password; idx11/12 clásicas muertas).
- Sops `secrets/secrets.enc.yaml` (monorepo, hotfix, llaves/privado/vault + 13 worktrees a nivel claves): `kaggle_main` + `kaggle_testing.accounts` 13, idénticas campo a campo al almacén vivo (comparación en memoria, sin imprimir valores).
- `~/workspace/mesh-vault-investigate/secrets/CREDENTIALS_DB.json`: sin entradas Kaggle.
- Réplicas `llaves/privado/kaggle/`, `.aws-migracion-replica/docker/secrets-staging/`, `.rescate-temporales-2026-12-09/.../mat-test/.kaggle/`: idénticas, sin cuentas extra. `~/.config/kaggle/` vacío.
- Skills `kaggle-lab`/`kaggle-controls`, `CENSO-CUENTAS-I.md`, `LLAVES-KAGGLE-NODOS.md`: principal + 7 testing, nada más.

## Evidencia
- `cm3-censo-total.py` (SDK `get_accelerator_quota_statistics` + `list_kernels` PROFILE/user, credencial transitoria en memoria, errores saneados), `cm3-censo-total.json` (14 entradas, cuota cruda + top-10 kernels de las 8), `cm3-censo-total.log` (cuota 130,2 s, list 57,6 s con resume; quota_ok 9/14 entradas = 8 cuentas distintas + 1 duplicado vivo).
- Verificado: 0 coincidencias de prefijo de token en py/json/log/este md. Solo lectura: sin push/cancel/descarga, kmap no tocado (solo apareció en el listado de la principal), nada parado, cero locales, nada en /tmp.
