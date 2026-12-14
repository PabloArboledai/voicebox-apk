# Llaves Kaggle clúster Voicebox — distribución y auto-autenticación E2E
Coordinador E, 2026-12-11 13:15–13:42 MST. Sin valores en este documento: solo cuentas, rutas y resultados.

## Tabla nodo × cuenta × usable (prueba real `kaggle quota`, solo lectura, sin quemar GPU)
Cuota al probar: desintel GPU 29.91/30h, TPU 20/20, refresh 2026-12-12; demás GPU 30/30h, TPU 20/20.

| Nodo | desintel | descargaintelectual | felipeoctavi0 | eduardolicatero | miguelmartinez119 | pabloalboreda | Tiempo/cuenta |
|---|---|---|---|---|---|---|---|
| 🟢 Esta VM | 🟢 sí | 🟢 sí | 🟢 sí | 🟢 sí | 🟢 sí | 🟢 sí | 3.8–4.8 s (vía socks5h :1080) |
| 🟢 Lenovo | 🟢 sí | 🟢 sí | 🟢 sí | 🟢 sí | 🟢 sí | 🟢 sí | 0.9–1.0 s directo |
| 🟢 HP CPU | 🟢 sí | 🟢 sí | 🟢 sí | 🟢 sí | 🟢 sí | 🟢 sí | 1.2–1.3 s (desintel 9.4 s primera) |
| 🔴 ThinkPad | 🔴 no probado | 🔴 | 🔴 | 🔴 | 🔴 | 🔴 | nodo inalcanzable, ver abajo |
| 🔴 HP One | 🔴 no probado | 🔴 | 🔴 | 🔴 | 🔴 | 🔴 | nodo inalcanzable, ver abajo |

Extra E2E: `kaggle kernels list --mine` como desintel desde la VM 🟢 4.0 s (lista real devuelta).
nubeplay7 y eduardo_ramirez no son cuentas Kaggle (confirmado por Rubén), fuera de la tabla.

## Almacenes por nodo (solo rutas)
- VM: `~/.kaggle/testing-accounts.json` (600, 13 entradas; índices 0–5 = clúster Voicebox en el orden de la tabla, 6 = descargaintelectual7). Fuente canónica cifrada: `secrets/secrets.enc.yaml` sección `kaggle_testing` en el monorepo (sops/age).
- Lenovo: `F:\kaggle-cluster\testing-accounts.json` + `F:\kaggle-cluster\test_kaggle_cluster.py`, ACL solo `Usuario:F` sin herencia. Regla de discos cumplida: F: con 762 GB libres, nada en C:, disco 2 TB no tocado. Transferido por SSH de la malla (scp cifrado), nunca en claro en carpetas compartidas ni repo.
- HP CPU: `%USERPROFILE%\.kaggle\testing-accounts.json` + script de prueba, ACL solo `cpuhp:F` sin herencia. Único disco útil C: (3.7 GB libres, D: 0) — archivo de 1.3 KB; vigilar espacio del nodo por otro frente. Transferido por stdin de SSH (mux), sin pasar por argv ni logs; scp directo falló por proxy EOF.
- ThinkPad / HP One: sin instalar aún (inalcanzables). Al volver: correr el bootstrap (Linux/VM) o repetir la instalación por SSH + script de prueba (Windows), 5 min.

## Bootstrap / auto-auth — sobrevive reemplazo de VM 🟢 probado en limpio
Simulación agente nuevo/VM reemplazada: HOME limpio en workspace sin credenciales previas, solo llave age provisionada en `~/.config/sops/age/keys.txt` (600) y sops/age en `~/workspace/bin`:
1. `bash ops/vault/bootstrap.sh` → 22.3 s, materializó 15 archivos, 14/14 requeridos presentes en 600, incluido `.kaggle/testing-accounts.json` (sha256 idéntico al almacén vivo).
2. Auth+cuota con ese almacén recién materializado: 🟢 6/6 cuentas, 2.7–4.4 s/cuenta.
3. La copia de prueba se borró al terminar (no quedan copias extra).
Avisos del bootstrap en limpio (no afectan Kaggle): boto3 no instaló por egress, git pull falló por cambios locales y siguió con inventario local. En VM nueva real el pull trae el inventario cifrado más reciente y la llave age llega por el repo privado de la llave si no está provisionada (bootstrap lo intenta solo).
Conclusión: Rubén no tiene que pasar credenciales nunca más para este clúster; un agente nuevo corre el bootstrap y usa las 6 cuentas.

## Cómo usa un agente nuevo una cuenta (patrón, sin valores)
- VM/Linux: `ALL_PROXY=socks5h://127.0.0.1:1080 python3 ops/kaggle-lab/kaggle_lab.py <índice 0-5> quota|kernels list --mine|...` (índices: 0 desintel, 1 descargaintelectual, 2 felipeoctavi0, 3 eduardolicatero, 4 miguelmartinez119, 5 pabloalboreda). Sin el proxy socks, la VM da timeout/SSL contra api.kaggle.com (egress directo degradado; el fwdproxy :18080 estaba caído al probar).
- Lenovo: `python F:\kaggle-cluster\test_kaggle_cluster.py F:\kaggle-cluster\testing-accounts.json kaggle` para verificar las 6; para trabajo, leer el índice del almacén y pasar el token solo como variable transitoria `KAGGLE_API_TOKEN` al subproceso, nunca imprimirlo.
- HP CPU: igual con `%USERPROFILE%\.kaggle\testing-accounts.json`.
- Reglas: nunca dos pushes a la misma cuenta a la vez (lock kaggle-testing), verificar cuota antes de quemar GPU, sesiones máx 12 h, ~30 h GPU/semana/cuenta.

## Bloqueos exactos
- 🔴 ThinkPad: SSH directo `proxy: EOF / Connection closed by UNKNOWN port 65535`, fallback mux bastión `master no quedó vivo`; desde Lenovo LAN `Test-NetConnection 192.168.1.68:22 = False`. Siguiente paso: al volver el nodo, instalar almacén+script y correr la prueba 6/6.
- 🔴 HP One: mismo patrón mux/proxy EOF; desde Lenovo LAN `192.168.1.134:22 = False` (coincide con HP One apagado reportado hoy). Siguiente paso: al encender, `ops/vault/bootstrap.sh` en el nodo (tiene llave age provisionada según VAULT.md) y prueba 6/6.
- 🟡 VM egress: directo a Kaggle timeout 45 s×6 y SSL error; resuelto con socks5h :1080 (6/6 verde). Si el socks cae, verificar desde Lenovo/HP CPU que sí tienen salida directa ~1 s.
