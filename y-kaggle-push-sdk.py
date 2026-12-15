#!/usr/bin/env python3
"""CM4 oleada Y VOICEBOX solo Kaggle: push idempotente parametrizado por cuentas.

SOLO se ejecuta bajo lock kaggle-testing (ver y-oleada.sh, patron x-repush-loop.sh)
y SOLO a cuentas que CM3 confirme con saldo en ESTADO-CM3-CENSO-TOTAL.md.
Antes de empujar CADA cuenta verifica en vivo:
  1. cuota GPU/TPU (saldo = total-used-reserved > 0 para gpu/tpu; cpu sin cuota),
  2. ningun kernel voicebox-{w,x,y}-{cpu,cpu2,gpu,tpu} RUNNING/QUEUED (si hay, SKIP cuenta),
  3. fix anti-carrera AT: COMPLETE sin marker .descargado y espera <2h => SKIP slug.
Las 7 cuentas W/X se excluyen por defecto (no duplicar; vigilante pid5017/repush
pid5108 intactos, este script no los toca). kmap no se toca ni se lee.
Credenciales SOLO por ruta, valor transitorio en memoria, nunca impreso/escrito:
  --accounts-file lista.json  [{username, store?, index?}] o [username,...]
  --cred-file ruta.json       almacen extra [{username, kgat|key}] o {username:{...}}
  resolucion: accounts-file(store+index|kgat|key) -> ~/.kaggle/testing-accounts.json
  (indices 0-6 = 7 conocidas; o entrada con username+kgat/key) -> ~/.kaggle/kaggle.json
  -> --cred-file. Sin credencial resuelta: SKIP_SIN_CREDENCIAL, no se inventa nada.
Uso (bajo lock): y-oleada.sh --accounts-file <lista-cm3.json> [--check-only|--dry-run]
"""
import argparse, json, os, re, subprocess, sys, time
from pathlib import Path
ROOT = Path.home() / "workspace/voicebox-apk"
DEST = ROOT / "audios/continuo-kaggle"
KNOWN7 = ["desintel", "descargaintelectual", "felipeoctavi0", "eduardolicatero",
          "miguelmartinez119", "pabloalboreda", "descargaintelectual7"]
KINDS = ["y-cpu", "y-cpu2", "y-gpu", "y-tpu"]
VB_SLUGS = [f"voicebox-{w}-{k}" for w in ("w", "x", "y") for k in ("cpu", "cpu2", "gpu", "tpu")]

def load_list(path):
    data = json.load(open(os.path.expanduser(path)))
    if isinstance(data, dict):
        data = data.get("accounts") or data.get("cuentas") or []
    return data

def token_of(entry):
    if isinstance(entry, dict):
        for k in ("kgat", "key", "api_token", "token"):
            if entry.get(k):
                return entry[k]
    return None

def auth_of(entry, user):
    """kwargs KaggleHttpClient: kgat/api_token -> api_token; key clasica ->
    username+password (patron cm3-censo-total.py, verificado principal OK)."""
    if isinstance(entry, dict):
        for k in ("kgat", "api_token", "token"):
            if entry.get(k):
                return {"api_token": entry[k]}
        if entry.get("key"):
            return {"username": entry.get("username") or user, "password": entry["key"]}
    return None

def resolve_token(spec, cred_files):
    """Devuelve (token|None, fuente_sin_valor). Nunca imprime el valor."""
    user = spec["username"]
    if token_of(spec):
        return auth_of(spec, user), "accounts-file(entrada)"
    if spec.get("store"):
        try:
            data = json.load(open(os.path.expanduser(spec["store"])))
            if isinstance(data, list) and spec.get("index") is not None:
                t = auth_of(data[int(spec["index"])], user)
                if t:
                    return t, f"{spec['store']}[{spec['index']}]"
            for e in (data if isinstance(data, list) else []):
                if isinstance(e, dict) and e.get("username") == user and auth_of(e, user):
                    return auth_of(e, user), f"{spec['store']}(username)"
            if isinstance(data, dict) and auth_of(data.get(user, {}), user):
                return auth_of(data[user], user), f"{spec['store']}(username)"
        except Exception as e:
            return None, f"{spec['store']}: {type(e).__name__}"
    ta = Path.home() / ".kaggle/testing-accounts.json"
    try:
        data = json.load(open(ta))
        if user in KNOWN7:
            t = auth_of(data[KNOWN7.index(user)], user)
            if t:
                return t, "~/.kaggle/testing-accounts.json[indice-conocido]"
        for i, e in enumerate(data):
            if isinstance(e, dict) and e.get("username") == user and auth_of(e, user):
                return auth_of(e, user), f"~/.kaggle/testing-accounts.json[{i}]"
    except Exception:
        pass
    kj = Path.home() / ".kaggle/kaggle.json"
    try:
        e = json.load(open(kj))
        if e.get("username") == user and auth_of(e, user):
            return auth_of(e, user), "~/.kaggle/kaggle.json"
    except Exception:
        pass
    for cf in cred_files:
        try:
            data = json.load(open(os.path.expanduser(cf)))
            entries = data if isinstance(data, list) else [
                dict(v, username=k) for k, v in data.items() if isinstance(v, dict)]
            for e in entries:
                if isinstance(e, dict) and e.get("username") == user and auth_of(e, user):
                    return auth_of(e, user), f"{cf}(username)"
        except Exception:
            pass
    return None, "sin-resolver"

def secs(v):
    m = re.fullmatch(r"(\d+(?:\.\d+)?)s", str(v or "0s"))
    return float(m.group(1)) if m else 0.0

def saldo(quota_data, kind):
    q = (quota_data or {}).get("gpuQuota" if kind == "y-gpu" else "tpuQuota") or {}
    return secs(q.get("totalTimeAllowed")) - secs(q.get("timeUsed")) - secs(q.get("timeReserved"))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--accounts", default="")
    ap.add_argument("--accounts-file", default="")
    ap.add_argument("--cred-file", action="append", default=[])
    ap.add_argument("--kinds", default=",".join(KINDS))
    ap.add_argument("--check-only", action="store_true", help="cuota+status, sin generar ni push")
    ap.add_argument("--dry-run", action="store_true", help="genera kernels, verifica, sin push")
    ap.add_argument("--allow-known7", action="store_true")
    args = ap.parse_args()
    kinds = [k.strip() for k in args.kinds.split(",") if k.strip() in KINDS]
    specs = []
    if args.accounts:
        specs += [{"username": a.strip()} for a in args.accounts.split(",") if a.strip()]
    if args.accounts_file:
        for e in load_list(args.accounts_file):
            specs.append({"username": e} if isinstance(e, str)
                         else {"username": e.get("username") or e.get("cuenta") or e.get("user"),
                               "store": e.get("store"), "index": e.get("index"),
                               **{k: e[k] for k in ("kgat", "key") if e.get(k)}})
    seen, uniq = set(), []
    for s in specs:
        if s["username"] and s["username"] not in seen:
            seen.add(s["username"]); uniq.append(s)
    specs = uniq
    if not specs:
        sys.exit("sin cuentas: espera la lista CM3 con saldo (ESTADO-CM3-CENSO-TOTAL.md)")
    if not args.allow_known7:
        excl = [s["username"] for s in specs if s["username"] in KNOWN7]
        specs = [s for s in specs if s["username"] not in KNOWN7]
        if excl:
            print("EXCLUIDAS conocidas W/X (no duplicar):", ",".join(excl), flush=True)
    if not specs:
        sys.exit("ninguna cuenta nueva tras excluir las 7 W/X")

    if not args.check_only:  # generar kernels Y de estas cuentas (idempotente)
        gen = [sys.executable, str(ROOT / "servicio/batch-y-kaggle/generar-y.py"),
               "--accounts", ",".join(s["username"] for s in specs)]
        if args.allow_known7:
            gen.append("--allow-known7")
        r = subprocess.run(gen, capture_output=True, text=True)
        print(r.stdout[-2000:], r.stderr[-500:], flush=True)
        if r.returncode != 0:
            sys.exit(f"generar-y rc={r.returncode}")

    from kagglesdk.kaggle_http_client import KaggleHttpClient
    from kagglesdk.kernels.services.kernels_api_service import KernelsApiClient
    from kagglesdk.kernels.types.kernels_api_service import (
        ApiGetAcceleratorQuotaStatisticsRequest, ApiGetKernelSessionStatusRequest,
        ApiSaveKernelRequest)

    def call(fn):
        t = time.time()
        try:
            r = fn(); d = r.to_dict() if hasattr(r, "to_dict") else str(r)
            return {"ok": True, "s": round(time.time() - t, 1), "data": d}
        except Exception as e:
            return {"ok": False, "s": round(time.time() - t, 1),
                    "error": f"{type(e).__name__}: {e}"[:400]}

    def status(c, u, slug):
        req = ApiGetKernelSessionStatusRequest(); req.user_name = u; req.kernel_slug = slug
        return call(lambda: c.get_kernel_session_status(req))

    def estado(r):
        if not r.get("ok"):
            return "ERROR_404" if "404" in r.get("error", "") else "ERROR"
        return (r.get("data") or {}).get("status", "QUEUED")  # {} = QUEUED verificado

    out = []
    for spec in specs:  # secuencial por cuenta: sin doble push, orden determinista
        u = spec["username"]
        token, fuente = resolve_token(spec, args.cred_file)
        if not token:
            print(u, "SKIP_SIN_CREDENCIAL fuente:", fuente, flush=True)
            out.append({"cuenta": u, "slug": "-", "accion": "skip-sin-credencial", "fuente": fuente})
            continue
        c = KernelsApiClient(KaggleHttpClient(**token)); token = None
        quota = call(lambda: c.get_accelerator_quota_statistics(
            ApiGetAcceleratorQuotaStatisticsRequest()))
        qd = quota.get("data") if quota.get("ok") else {}
        print(u, "cuota gpu_saldo_s", saldo(qd, "y-gpu"), "tpu_saldo_s", saldo(qd, "y-tpu"),
              "refresh", (qd or {}).get("quotaRefreshTime"), "fuente", fuente, flush=True)
        if not quota.get("ok"):
            print(u, "SKIP cuota error, no push a ciegas", quota, flush=True)
            out.append({"cuenta": u, "slug": "-", "accion": "skip-cuota-error", "quota": quota})
            continue
        import concurrent.futures as _cf
        with _cf.ThreadPoolExecutor(12) as _ex:
            previos = dict(zip(VB_SLUGS, _ex.map(lambda s: estado(status(c, u, s)), VB_SLUGS)))
        en_curso = [s for s, e in previos.items() if e in ("RUNNING", "QUEUED")]
        print(u, "voicebox previos", previos, flush=True)
        if en_curso:
            print(u, "SKIP cuenta: voicebox ya en curso", en_curso, flush=True)
            out.append({"cuenta": u, "slug": "-", "accion": "skip-en-curso",
                        "en_curso": en_curso, "previos": previos, "quota": quota})
            continue
        for kind in kinds:
            slug = f"voicebox-{kind}"
            if kind in ("y-gpu", "y-tpu") and quota.get("ok") and saldo(qd, kind) <= 0:
                print(u, slug, "SKIP sin saldo", kind, flush=True)
                out.append({"cuenta": u, "slug": slug, "accion": "skip-sin-saldo", "quota": quota})
                continue
            if args.check_only or args.dry_run:
                print(u, slug, "CHECK_OK listo para push" if args.check_only else "DRY listo", flush=True)
                out.append({"cuenta": u, "slug": slug,
                            "accion": "check-ok" if args.check_only else "dry-ok",
                            "previos": previos, "quota": quota})
                continue
            d = ROOT / "servicio/batch-y-kaggle" / kind / u
            meta = json.load(open(d / "kernel-metadata.json"))
            code = (d / meta["code_file"]).read_text()
            st = status(c, u, slug)  # re-verificacion inmediata antes de empujar
            if estado(st) in ("RUNNING", "QUEUED"):
                print(u, slug, "SKIP queued/running", st, flush=True)
                out.append({"cuenta": u, "slug": slug, "accion": "skip-en-curso", "pre": st})
                continue
            dest = DEST / f"{u}-{slug}"
            if estado(st) == "COMPLETE" and not (dest / ".descargado").exists():
                espera = dest / ".espera-descarga"; dest.mkdir(parents=True, exist_ok=True)
                if not espera.exists():
                    espera.write_text(str(time.time()))
                if time.time() - float(espera.read_text()) < 7200:
                    print(u, slug, "SKIP complete-sin-descargar (descarga primero)", flush=True)
                    out.append({"cuenta": u, "slug": slug, "accion": "skip-espera-descarga", "pre": st})
                    continue
            req = ApiSaveKernelRequest(); req.slug = meta["id"]; req.new_title = meta["title"]
            req.text = code; req.language = "python"; req.kernel_type = "script"
            req.is_private = True; req.enable_gpu = meta.get("enable_gpu", False)
            req.enable_tpu = meta.get("enable_tpu", False); req.enable_internet = True
            if meta.get("machine_shape"):
                req.machine_shape = meta["machine_shape"]
            pr = call(lambda: c.save_kernel(req)); print(u, slug, "PUSH", pr, flush=True)
            if pr.get("ok"):
                dest.mkdir(parents=True, exist_ok=True)
                (dest / ".descargado").unlink(missing_ok=True)
                (dest / ".espera-descarga").unlink(missing_ok=True)
                (dest / ".ultimo-push").write_text(str(time.time()))
            post = status(c, u, slug); print(u, slug, "POST", estado(post), post, flush=True)
            out.append({"cuenta": u, "slug": slug, "accion": "push", "pre": st,
                        "push": pr, "post": post, "quota": quota, "fuente": fuente})
    DEST.mkdir(parents=True, exist_ok=True)
    p = DEST / "push-y-sdk.json"
    prev = json.loads(p.read_text()) if p.exists() else []
    p.write_text(json.dumps(prev + out, indent=2, ensure_ascii=False, default=str))
    print("PUSH_Y_DONE", len(out),
          {a: sum(1 for r in out if r["accion"] == a) for a in sorted({r["accion"] for r in out})})

if __name__ == "__main__":
    main()
