#!/usr/bin/env python3
"""BR2: vigila/descarga proximos COMPLETE X sin marker (baseline BQ cierre 2026-12-14 22:13 MST wav840 RIFF840/840 bytes912,947,296 markers31 espera6 X13R+9Q+6C; al inicio BR 23:20 MST markers32 espera1 .part0; vigilante pid17737/repush pid17738 unicos relanzados 23:20 MST, vigilante puede descargar COMPLETE sin marker y crear markers en paralelo: anti-duplicado estricto, re-verificar destino/marker antes de cada descarga y antes de mover, staging br2-staging/, RIFF doble lectura).
Basado en as1-download.py, generalizado a 28 X (7 cuentas x cpu/tpu/cpu2/gpu)
o candidatos por argv cuenta/slug. Marker manda: .descargado existe -> SKIP
sin status ni DL (sin duplicar; si aparece durante DL, no se mueve nada).
Solo descarga si status=COMPLETE, a staging br2-staging/ fuera de
continuo-kaggle, verifica wav RIFF/WAVE todos, mueve y escribe marker solo
con rc=0 y wav RIFF>=1. Credenciales solo por ruta
~/.kaggle/testing-accounts.json, nunca impresas. Cero push, cero locales, kmap intacto."""
import json, os, shutil, subprocess, sys, time, concurrent.futures
from pathlib import Path

USERS = ["desintel", "descargaintelectual", "felipeoctavi0", "eduardolicatero",
         "miguelmartinez119", "pabloalboreda", "descargaintelectual7"]
SLUGS = ["voicebox-x-cpu", "voicebox-x-tpu", "voicebox-x-cpu2", "voicebox-x-gpu"]
ROOT = Path.home() / "workspace/voicebox-apk"
DEST = ROOT / "audios/continuo-kaggle"
STAGE = ROOT / "br2-staging"
accounts = json.load(open(Path.home() / ".kaggle/testing-accounts.json"))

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

def run(idx, args, timeout=900):
    env = dict(os.environ); env["KAGGLE_API_TOKEN"] = accounts[idx]["kgat"]
    env.pop("KAGGLE_USERNAME", None); env.pop("KAGGLE_KEY", None)
    t = time.time()
    try:
        r = subprocess.run([str(Path.home() / ".venv-kaggle/bin/kaggle")] + args,
                           env=env, capture_output=True, text=True, timeout=timeout)
        return r.returncode, round(time.time() - t, 1), (r.stdout + r.stderr).strip()[-400:]
    except Exception as e:
        return -1, round(time.time() - t, 1), f"{type(e).__name__} {e}"

def status_sdk(idx, u, slug):
    """Status por SDK (como repush, mas rapido que CLI bajo contencion); {} = QUEUED."""
    t = time.time()
    try:
        from kagglesdk.kaggle_http_client import KaggleHttpClient
        from kagglesdk.kernels.services.kernels_api_service import KernelsApiClient
        from kagglesdk.kernels.types.kernels_api_service import ApiGetKernelSessionStatusRequest
        c = KernelsApiClient(KaggleHttpClient(api_token=accounts[idx]["kgat"]))
        req = ApiGetKernelSessionStatusRequest(); req.user_name = u; req.kernel_slug = slug
        r = c.get_kernel_session_status(req)
        d = r.to_dict() if hasattr(r, "to_dict") else {}
        st = d.get("status") or "QUEUED"
        return 0, round(time.time() - t, 1), f"SDK status {st} {d}"
    except Exception as e:
        return -1, round(time.time() - t, 1), f"SDK {type(e).__name__} {e}"[:300]

def riff_ok(p):
    with p.open("rb") as fh: h = fh.read(12)
    return h[:4] == b"RIFF" and h[8:12] == b"WAVE"

def one(pair):
    u, slug = pair; idx = USERS.index(u)
    final = DEST / f"{u}-{slug}"
    res = {"cuenta": u, "slug": slug, "destino": str(final)}
    if (final / ".descargado").exists():
        res["accion"] = "SKIP_marker_existe_no_duplicar"
        print(time.strftime("%F %T"), u, slug, res["accion"], flush=True); return res
    rc, s, out = status_sdk(idx, u, slug)
    if rc != 0:  # fallback CLI as1
        rc, s, out = run(idx, ["kernels", "status", f"{u}/{slug}"])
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
    if stage.exists(): shutil.rmtree(stage)
    stage.mkdir(parents=True)
    for intento in (1, 2):
        if (final / ".descargado").exists() or (final.exists() and list(final.glob("*.wav"))):
            res["accion"] = "SKIP_marker_o_wav_aparecio_antes_de_DL_no_duplicar"
            print(time.strftime("%F %T"), u, slug, res["accion"], flush=True)
            return res
        rc, s, out = run(idx, ["kernels", "output", f"{u}/{slug}", "-p", str(stage)])
        files = sorted(f for f in stage.iterdir() if f.is_file())
        wav = [f for f in files if f.name.endswith(".wav")]
        riff1 = sum(1 for p in wav if riff_ok(p))
        riff = sum(1 for p in wav if riff_ok(p))  # RIFF doble lectura
        if riff != riff1: riff = -1
        res.update(intento=intento, dl_rc=rc, dl_s=s, dl_out=out[-200:],
                   staging=str(stage), files=[f.name for f in files],
                   n_files=len(files), n_wav=len(wav), riff_wave=riff,
                   bytes_files=sum(f.stat().st_size for f in files),
                   bytes_wav=sum(f.stat().st_size for f in wav))
        print(time.strftime("%F %T"), u, slug, "DL", intento, rc, s,
              "files", len(files), "wav", len(wav), "riff", riff,
              "bytes", res["bytes_files"], out[-160:], flush=True)
        if rc == 0 and wav and riff == len(wav): break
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
    elif res.get("dl_rc") == 0 and res.get("n_wav", 0) >= 1 and res.get("riff_wave") == res.get("n_wav"):
        if (final / ".descargado").exists() or (final.exists() and list(final.glob("*.wav"))):
            res["accion"] = "SKIP_marker_o_wav_aparecio_durante_DL_no_duplicar"
        else:
            final.mkdir(parents=True, exist_ok=True)
            for f in sorted(stage.iterdir()):
                if f.is_file(): shutil.move(str(f), str(final / f.name))
            names = sorted(f.name for f in final.iterdir() if f.is_file())
            (final / ".descargado").write_text("\n".join(names))
            (final / ".espera-descarga").unlink(missing_ok=True)
            res["accion"] = "MOVIDO_Y_MARKER_ESCRITO"; res["marker_files"] = names
        print(time.strftime("%F %T"), u, slug, res["accion"], flush=True)
    else:
        res["accion"] = "SIN_MARKER_DL_no_valida_staging_conservado"
        print(time.strftime("%F %T"), u, slug, res["accion"], flush=True)
    return res

if __name__ == "__main__":
    if len(sys.argv) > 1:
        cand = [tuple(a.split("/", 1)) for a in sys.argv[1:]]
    else:
        cand = [(u, s) for u in USERS for s in SLUGS]
    antes = counts()
    print(time.strftime("%F %T"), "BR2 ANTES", antes, "candidatos", len(cand), flush=True)
    doc = {"ts_inicio": time.strftime("%F %T"), "antes": antes, "candidatos": []}
    # 7 en paralelo (una por cuenta, como vigilante); slugs de una cuenta en serie via map por cuenta
    def per_user(u):
        return [one(p) for p in cand if p[0] == u]
    users = sorted({u for u, _ in cand}, key=USERS.index)
    with concurrent.futures.ThreadPoolExecutor(7) as ex:
        doc["candidatos"] = [r for sub in ex.map(per_user, users) for r in sub]
    doc["despues"] = counts(); doc["ts_fin"] = time.strftime("%F %T")
    (ROOT / "br2-download.json").write_text(json.dumps(doc, indent=2, ensure_ascii=False))
    print(time.strftime("%F %T"), "BR2 DESPUES", doc["despues"], flush=True)
    print("BR2_DONE", flush=True)
