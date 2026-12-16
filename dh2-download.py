#!/usr/bin/env python3
"""DH2 2026-12-16 01:44 MST (baseline DG wav876 bytes952565932 markers34 .part0 espera1 descargaintelectual7-voicebox-x-cpu2, X10R, Y fernandocarrerar cpu RUNNING cpu2/tpu ya descargados +36, vigilante pid2121/repush pid2572 vivos unicos NO duplicar ni parar): 3 barridos Y4+X28=32 espaciados ~10min via dh2-watch.sh, prioridad Y voicebox-y-cpu al COMPLETE, descarga solo COMPLETE sin marker .descargado. Guarda anti-duplicado estricta: COMPLETE con 18 wav previos o marker -> SKIP, nunca re-descargar ni duplicar; SKIP tambien si wav/marker aparece tras status/antes/durante DL (vigilante). Timeout DL 3600, --page-size 200, staging dh2-staging reanudable (no borrar parcial). Marker solo tras RIFF doble + sha256 staging/final + sha256 manifest OK (manifest_checked>0 y manifest_sha_ok True). Oleadas solo via repush existente bajo lock, cero push directo Kaggle. Credenciales por ruta ~/.kaggle/testing-accounts.json y ~/.kaggle/kaggle.json, nunca valores. Cero locales Ruben, solo Kaggle, cero audios no-Kaggle, kmap intacto, nada /tmp, no push GitHub."""
import hashlib, json, os, shutil, subprocess, sys, time, concurrent.futures
from pathlib import Path

USERS = ["desintel", "descargaintelectual", "felipeoctavi0", "eduardolicatero",
         "miguelmartinez119", "pabloalboreda", "descargaintelectual7"]
SLUGS = ["voicebox-x-cpu", "voicebox-x-tpu", "voicebox-x-cpu2", "voicebox-x-gpu"]
Y_USER = "fernandocarrerar"
Y_SLUGS = ["voicebox-y-cpu", "voicebox-y-cpu2", "voicebox-y-gpu", "voicebox-y-tpu"]
ALL_USERS = [Y_USER] + USERS
ROOT = Path.home() / "workspace/voicebox-apk"
DEST = ROOT / "audios/continuo-kaggle"
STAGE = ROOT / "dh2-staging"
accounts = json.load(open(Path.home() / ".kaggle/testing-accounts.json"))
principal = json.load(open(Path.home() / ".kaggle/kaggle.json"))  # fernandocarrerar, clasica

def counts():
    wav = list(DEST.rglob("*.wav")); riff = 0
    for p in wav:
        try:
            with p.open("rb") as f: h = f.read(12)
            if h[:4] == b"RIFF" and h[8:12] == b"WAVE": riff += 1
        except Exception: pass
    return {"wav": len(wav), "bytes_wav": sum(p.stat().st_size for p in wav),
            "markers": len(list(DEST.rglob(".descargado"))),
            "part": len(list(DEST.rglob("*.part"))), "riff_wave": riff,
            "espera_descarga": len(list(DEST.rglob(".espera-descarga")))}

def run(u, args, timeout=900):
    env = dict(os.environ)
    if u == Y_USER:
        env.pop("KAGGLE_API_TOKEN", None)
        env["KAGGLE_USERNAME"] = principal["username"]; env["KAGGLE_KEY"] = principal["key"]
    else:
        env["KAGGLE_API_TOKEN"] = accounts[USERS.index(u)]["kgat"]
        env.pop("KAGGLE_USERNAME", None); env.pop("KAGGLE_KEY", None)
    t = time.time()
    try:
        r = subprocess.run([str(Path.home() / ".venv-kaggle/bin/kaggle")] + args,
                           env=env, capture_output=True, text=True, timeout=timeout)
        return r.returncode, round(time.time() - t, 1), (r.stdout + r.stderr).strip()[-400:]
    except Exception as e:
        return -1, round(time.time() - t, 1), f"{type(e).__name__} {e}"

def status_sdk(u, slug):
    """Status por SDK (como repush, mas rapido que CLI bajo contencion); {} = QUEUED."""
    t = time.time()
    try:
        from kagglesdk.kaggle_http_client import KaggleHttpClient
        from kagglesdk.kernels.services.kernels_api_service import KernelsApiClient
        from kagglesdk.kernels.types.kernels_api_service import ApiGetKernelSessionStatusRequest
        kw = ({"username": principal["username"], "password": principal["key"]}
              if u == Y_USER else {"api_token": accounts[USERS.index(u)]["kgat"]})
        c = KernelsApiClient(KaggleHttpClient(**kw))
        req = ApiGetKernelSessionStatusRequest(); req.user_name = u; req.kernel_slug = slug
        r = c.get_kernel_session_status(req)
        d = r.to_dict() if hasattr(r, "to_dict") else {}
        st = d.get("status") or "QUEUED"
        return 0, round(time.time() - t, 1), f"SDK status {st} {d}"
    except Exception as e:
        return -1, round(time.time() - t, 1), f"SDK {type(e).__name__} {e}"[:300]

def sha256(p):
    h = hashlib.sha256()
    with p.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""): h.update(chunk)
    return h.hexdigest()

def riff_ok(p):
    with p.open("rb") as fh: h = fh.read(12)
    return h[:4] == b"RIFF" and h[8:12] == b"WAVE"

def manifest_sha(stage):
    """sha256 esperados segun manifest*.json en staging, si existe.
    Formato Kaggle: {"jobs":[{"name":<sin .wav>,"sha256":...}]}.
    Devuelve (dict nombre.wav->sha, nombre_manifest|None)."""
    for mf in sorted(stage.glob("manifest*.json")):
        try:
            data = json.loads(mf.read_text())
        except Exception:
            continue
        out = {}
        jobs = data.get("jobs") if isinstance(data, dict) else data
        if isinstance(jobs, list):
            for j in jobs:
                if isinstance(j, dict) and j.get("sha256") and (j.get("name") or j.get("file")):
                    n = j.get("name") or j.get("file")
                    if not n.endswith(".wav"): n += ".wav"
                    out[n] = j["sha256"]
        if out:
            return out, mf.name
    return {}, None

def one(pair):
    u, slug = pair
    esperados = 18  # DH2 guarda estricta: 18 wav previos (X e Y output) o marker -> SKIP
    final = DEST / f"{u}-{slug}"
    res = {"cuenta": u, "slug": slug, "destino": str(final), "wav_esperados": esperados}
    if (final / ".descargado").exists():
        res["accion"] = "SKIP_marker_existe_no_duplicar"
        print(time.strftime("%F %T"), u, slug, res["accion"], flush=True); return res
    wav_previos0 = len(list(final.glob("*.wav"))) if final.exists() else 0
    res["wav_previos_inicio"] = wav_previos0
    if wav_previos0 >= esperados:
        res["accion"] = f"SKIP_{esperados}wav_ya_en_destino_no_duplicar"
        print(time.strftime("%F %T"), u, slug, res["accion"], wav_previos0, flush=True); return res
    rc, s, out = status_sdk(u, slug)
    if rc != 0:  # fallback CLI as1
        rc, s, out = run(u, ["kernels", "status", f"{u}/{slug}"])
    res.update(status_rc=rc, status_s=s, status_out=out[-200:])
    print(time.strftime("%F %T"), u, slug, "STATUS", rc, s, out[-140:], flush=True)
    if "COMPLETE" not in out:
        res["accion"] = "NO_COMPLETE_sin_DL"; return res
    wav_previos = len(list(final.glob("*.wav"))) if final.exists() else 0
    res["wav_previos_destino"] = wav_previos
    if wav_previos > 0:
        # Ya descargado (p.ej. descargaintelectual x-cpu/x-cpu2 y
        # felipeoctavi0 x-cpu2 sin marker por repush, o marker consumido
        # en ventana, o DL del vigilante en curso): el vigilante restaura
        # el marker. No duplicar su DL ni contarlo como nuevo.
        res["accion"] = "SKIP_restauracion_vigilante_wav_ya_en_destino_no_duplicar"
        print(time.strftime("%F %T"), u, slug, res["accion"], flush=True); return res
    if (final / ".descargado").exists():
        res["accion"] = "SKIP_marker_aparecio_tras_status_no_duplicar"
        print(time.strftime("%F %T"), u, slug, res["accion"], flush=True); return res
    stage = STAGE / f"{u}-{slug}"
    # DH2: staging reanudable (Y-cpu2 intento1 timeout 900s con 17 archivos/9 wav):
    # no borrar parcial; kaggle output sin -o salta archivos locales al dia.
    stage.mkdir(parents=True, exist_ok=True)
    for intento in (1, 2):
        if (final / ".descargado").exists() or (final.exists() and list(final.glob("*.wav"))):
            res["accion"] = "SKIP_marker_o_wav_aparecio_antes_de_DL_no_duplicar"
            print(time.strftime("%F %T"), u, slug, res["accion"], flush=True)
            return res
        rc, s, out = run(u, ["kernels", "output", f"{u}/{slug}", "-p", str(stage), "--page-size", "200"], timeout=3600)
        files = sorted(f for f in stage.iterdir() if f.is_file())
        wav = [f for f in files if f.name.endswith(".wav")]
        riff1 = sum(1 for p in wav if riff_ok(p))
        riff = sum(1 for p in wav if riff_ok(p))  # RIFF doble lectura
        if riff != riff1: riff = -1
        res.update(intento=intento, dl_rc=rc, dl_s=s, dl_out=out[-200:],
                   staging=str(stage), files=[f.name for f in files],
                   n_files=len(files), n_wav=len(wav), riff_wave=riff,
                   bytes_files=sum(f.stat().st_size for f in files),
                   bytes_wav=sum(f.stat().st_size for f in wav),
                   sha256_wav={f.name: sha256(f) for f in wav})
        msha, mname = manifest_sha(stage)
        # DH2: marker solo tras RIFF+sha256 manifest OK; sin manifest sha
        # verificado no se mueve ni se escribe marker (staging conservado).
        mcheck = {n: (res["sha256_wav"].get(n) == h) for n, h in msha.items()
                  if n in res["sha256_wav"]}
        res.update(manifest=mname, manifest_sha_ok=(all(mcheck.values()) if mcheck else None),
                   manifest_checked=len(mcheck))
        print(time.strftime("%F %T"), u, slug, "DL", intento, rc, s,
              "files", len(files), "wav", len(wav), "riff", riff,
              "bytes", res["bytes_files"], "manifest", mname,
              "manifest_sha_ok", res["manifest_sha_ok"], out[-160:], flush=True)
        if rc == 0 and wav and riff == len(wav) and res["manifest_sha_ok"] is True and res["manifest_checked"] > 0: break
        # Leccion previa: NO reintentar DL si el marker (o wav del vigilante)
        # ya aparecio en destino durante la DL; el vigilante ya cerro.
        if (final / ".descargado").exists() or (final.exists() and list(final.glob("*.wav"))):
            res["marker_aparecio_durante_DL"] = True
            print(time.strftime("%F %T"), u, slug,
                  "SKIP_marker_aparecio_durante_DL_no_reintentar", flush=True)
            break
    if res.get("marker_aparecio_durante_DL"):
        res["accion"] = "SKIP_marker_aparecio_durante_DL_no_reintentar_no_duplicar"
        print(time.strftime("%F %T"), u, slug, res["accion"], flush=True)
    elif res.get("dl_rc") == 0 and res.get("n_wav", 0) >= 1 and res.get("riff_wave") == res.get("n_wav") and res.get("manifest_sha_ok") is True and res.get("manifest_checked", 0) > 0:
        if (final / ".descargado").exists() or (final.exists() and list(final.glob("*.wav"))):
            res["accion"] = "SKIP_marker_o_wav_aparecio_durante_DL_no_duplicar"
        else:
            final.mkdir(parents=True, exist_ok=True)
            for f in sorted(stage.iterdir()):
                if f.is_file(): shutil.move(str(f), str(final / f.name))
            names = sorted(f.name for f in final.iterdir() if f.is_file())
            sha_final = {n: sha256(final / n) for n in names if n.endswith(".wav")}
            res["sha256_final"] = sha_final
            riff_final = sum(1 for n in sha_final if riff_ok(final / n))
            res["riff_final"] = riff_final
            if sha_final == res.get("sha256_wav") and riff_final == len(sha_final) and sha_final:
                (final / ".descargado").write_text("\n".join(names))
                (final / ".espera-descarga").unlink(missing_ok=True)
                res["accion"] = "MOVIDO_Y_MARKER_ESCRITO_TRAS_RIFF_SHA256"
            else:
                res["accion"] = "SIN_MARKER_RIFF_O_SHA256_NO_COINCIDE_TRAS_MOVER"
            res["marker_files"] = names
        print(time.strftime("%F %T"), u, slug, res["accion"], flush=True)
    else:
        res["accion"] = "SIN_MARKER_DL_no_valida_staging_conservado"
        print(time.strftime("%F %T"), u, slug, res["accion"], flush=True)
    return res

if __name__ == "__main__":
    if len(sys.argv) > 1:
        cand = [tuple(a.split("/", 1)) for a in sys.argv[1:]]
    else:
        cand = [(Y_USER, s) for s in Y_SLUGS] + [(u, s) for u in USERS for s in SLUGS]
    antes = counts()
    print(time.strftime("%F %T"), "DH2 ANTES", antes, "candidatos", len(cand), flush=True)
    doc = {"ts_inicio": time.strftime("%F %T"), "antes": antes, "candidatos": []}
    # 8 en paralelo (una por cuenta: fernandocarrerar Y + 7 X); slugs de una cuenta en serie
    def per_user(u):
        return [one(p) for p in cand if p[0] == u]
    users = sorted({u for u, _ in cand}, key=ALL_USERS.index)
    with concurrent.futures.ThreadPoolExecutor(8) as ex:
        doc["candidatos"] = [r for sub in ex.map(per_user, users) for r in sub]
    doc["despues"] = counts(); doc["ts_fin"] = time.strftime("%F %T")
    (ROOT / "dh2-download.json").write_text(json.dumps(doc, indent=2, ensure_ascii=False))
    print(time.strftime("%F %T"), "DH2 DESPUES", doc["despues"], flush=True)
    print("DH2_DONE", flush=True)
