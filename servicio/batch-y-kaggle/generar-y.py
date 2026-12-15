#!/usr/bin/env python3
"""CM4 oleada Y VOICEBOX solo Kaggle: generador parametrizado, SIN push.

Uso:
  generar-y.py --accounts user1,user2,... [--dry-run]
  generar-y.py --accounts-file lista.json [--dry-run]   # lista de usernames u objetos {username,...}

Por cuenta NUEVA genera 4 kernels voicebox-y-{cpu,cpu2,gpu,tpu}
(servicio/batch-y-kaggle/y-<kind>/<user>/continuo_kernel.py + kernel-metadata.json),
12 jobs/kernel (6 voces x 2 textos frescos), 42 voces rotadas por permutacion
coprima por tipo (distinta a W/X), textos motivadores con {hora} Ciudad Juarez
(el kernel calcula UTC-7 al correr). Reusa la plantilla probada de
batch-x-kaggle/generar-x.py (F5-Spanish, refs Opus 32k b64, salida /kaggle/working).
NO pushea, NO lee credenciales, nada en /tmp.
"""
import argparse, ast, base64, hashlib, json, os, re, subprocess, sys
ROOT = os.path.expanduser("~/workspace/voicebox-apk")
OUT = os.path.join(ROOT, "servicio/batch-y-kaggle")
SCRATCH = os.path.join(OUT, ".scratch-opus")
KNOWN7 = ["desintel", "descargaintelectual", "felipeoctavi0", "eduardolicatero",
          "miguelmartinez119", "pabloalboreda", "descargaintelectual7"]

TEXTOS = [
 ("y-motivadora",
  "Rubén, son las {hora} en Ciudad Juárez y una cuenta nueva de Kaggle se suma a la fila de voces. "
  "El saldo que estaba dormido ahora trabaja: la nube genera, tu casa descansa y ningún servidor local carga el esfuerzo. "
  "Cada audio nuevo es prueba viva de que el ecosistema crece sin frenar y sin pedirte un solo clic. "
  "Tú marcas el rumbo y las cuentas con saldo hacen el trabajo pesado, en orden, con evidencia y sin ruido. "
  "Voz a voz, cuenta a cuenta, el catálogo de cuarenta y dos voces sigue despierto para ti a toda hora."),
 ("y-resumen",
  "Resumen de la oleada Y a las {hora}, cocinada de principio a fin en Kaggle con cuentas de saldo fresco. "
  "Las cuarenta y dos voces rotan en un orden nuevo entre CPU, GPU y TPU, doce trabajos por kernel, sin duplicar lo que ya corre. "
  "Cada kernel guarda sus audios directo en la carpeta de trabajo de Kaggle, listos para bajar a la máquina virtual y verificarse. "
  "Si una cola se llena, el kernel espera su turno sin cancelar lo ajeno y cualquier error queda anotado tal cual. "
  "Así se aprovecha cada hora de cuota: la nube produce, la casa descansa y cada entrega llega comprobada."),
]

def load_kernel_template():
    src = open(os.path.join(ROOT, "servicio/batch-x-kaggle/generar-x.py")).read()
    tree = ast.parse(src)
    for node in tree.body:
        if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", "") == "KERNEL":
            k = ast.literal_eval(node.value)
            return (k.replace("X2-kaggle", "Y-kaggle").replace("evidence-x.json", "evidence-y.json")
                     .replace("manifest-x.json", "manifest-y.json").replace("ALL_DONE_X", "ALL_DONE_Y"))
    raise RuntimeError("KERNEL no encontrado en generar-x.py")

_cache = {}
def opus_b64(sample):
    if sample in _cache:
        return _cache[sample]
    os.makedirs(SCRATCH, exist_ok=True)
    tmp = os.path.join(SCRATCH, hashlib.sha256(sample.encode()).hexdigest()[:16] + ".opus")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", os.path.join(ROOT, sample),
                    "-ac", "1", "-ar", "24000", "-c:a", "libopus", "-b:a", "32k", tmp], check=True)
    data = open(tmp, "rb").read(); os.unlink(tmp)
    _cache[sample] = base64.b64encode(data).decode()
    return _cache[sample]

# kind, slug, gpu, tpu, shape, paso coprimo con 42, desplazamiento (distintos a X)
KINDS = [
    ("y-cpu",  "voicebox-y-cpu",  False, False, None,            13, 5),
    ("y-cpu2", "voicebox-y-cpu2", False, False, None,            19, 23),
    ("y-gpu",  "voicebox-y-gpu",  True,  False, "NvidiaTeslaT4", 29, 11),
    ("y-tpu",  "voicebox-y-tpu",  False, True,  "TpuV5E8",       31, 17),
]

def parse_accounts(args):
    accs = []
    if args.accounts:
        accs += [a.strip() for a in args.accounts.split(",") if a.strip()]
    if args.accounts_file:
        data = json.load(open(os.path.expanduser(args.accounts_file)))
        if isinstance(data, dict):
            data = data.get("accounts") or data.get("cuentas") or []
        for e in data:
            accs.append(e if isinstance(e, str) else (e.get("username") or e.get("cuenta") or e.get("user")))
    accs = [a for a in dict.fromkeys(accs) if a]
    bad = [a for a in accs if not re.fullmatch(r"[A-Za-z0-9_.-]+", a)]
    if bad:
        sys.exit(f"usernames invalidos: {bad}")
    return accs

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--accounts", default="")
    ap.add_argument("--accounts-file", default="")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--allow-known7", action="store_true",
                    help="permitir las 7 cuentas W/X (por defecto se excluyen: NO duplicar)")
    args = ap.parse_args()
    accounts = parse_accounts(args)
    if not accounts:
        sys.exit("sin cuentas: pasa --accounts o --accounts-file (lista CM3 con saldo)")
    if not args.allow_known7:
        excl = [a for a in accounts if a in KNOWN7]
        accounts = [a for a in accounts if a not in KNOWN7]
        if excl:
            print("EXCLUIDAS conocidas W/X (no duplicar):", ",".join(excl))
    if not accounts:
        sys.exit("ninguna cuenta nueva tras excluir las 7 W/X")
    cat = json.load(open(os.path.join(ROOT, "catalogo-voces.json")))
    assert len(cat) == 42, len(cat)
    kernel_tpl = load_kernel_template()
    particiones = []
    for kind, slug, gpu, tpu, shape, step, off in KINDS:
        perm = [cat[(off + step * i) % 42] for i in range(42)]
        assert len({v["id"] for v in perm}) == 42
        for p, acc in enumerate(accounts):
            start = (p * 6) % 42
            voces = [perm[(start + i) % 42] for i in range(6)]
            assert len({v["id"] for v in voces}) == 6
            jobs = []
            for j, v in enumerate(voces):
                nombre = v["name"].split("[")[0].strip()
                for t in range(2):
                    tname, tmpl = TEXTOS[(t + j) % 2]
                    jobs.append([f"y-{kind[2:]}-{tname}-{v['id']}", v["id"],
                                 f"Hola Rubén, soy {nombre}. " + tmpl])
            assert len(jobs) == 12 and all("{hora}" in j[2] for j in jobs)
            entry = {"cuenta": acc, "tipo": kind, "slug": slug, "gpu": gpu, "tpu": tpu,
                     "machine_shape": shape, "voces": [v["id"] for v in voces],
                     "jobs": [j[0] for j in jobs], "chars_total": sum(len(j[2]) for j in jobs)}
            if not args.dry_run:
                embed = [[v["id"], opus_b64(v["sample"]), v["ref_text"]] for v in voces]
                code = (kernel_tpl.replace("__CUENTA__", acc).replace("__SLUG__", slug)
                        .replace("__VOCES__", repr(embed)).replace("__JOBS__", repr(jobs)))
                d = os.path.join(OUT, kind, acc); os.makedirs(d, exist_ok=True)
                open(os.path.join(d, "continuo_kernel.py"), "w").write(code)
                meta = {"id": f"{acc}/{slug}", "title": f"Voicebox Y {kind[2:].upper()}",
                        "code_file": "continuo_kernel.py", "language": "python",
                        "kernel_type": "script", "is_private": True,
                        "enable_gpu": gpu, "enable_tpu": tpu, "enable_internet": True,
                        "dataset_sources": [], "competition_sources": [], "kernel_sources": []}
                if shape:
                    meta["machine_shape"] = shape
                json.dump(meta, open(os.path.join(d, "kernel-metadata.json"), "w"), indent=2)
                entry["kernel_bytes"] = len(code.encode())
                entry["sha256"] = hashlib.sha256(code.encode()).hexdigest()
            particiones.append(entry)
            print(acc, slug, "voces", len(voces), "jobs", len(jobs), "chars", entry["chars_total"],
                  "DRY" if args.dry_run else entry["sha256"][:12])
    if not args.dry_run:
        mf = os.path.join(OUT, "particiones-y.json")
        prev = json.load(open(mf))["particiones"] if os.path.exists(mf) else []
        keep = [p for p in prev if (p["cuenta"], p["slug"]) not in {(q["cuenta"], q["slug"]) for q in particiones}]
        json.dump({"oleada": "Y-kaggle", "base": "batch-x-kaggle/generar-x.py (plantilla probada)",
                   "particiones": keep + particiones}, open(mf, "w"), indent=2, ensure_ascii=False)
        if os.path.isdir(SCRATCH) and not os.listdir(SCRATCH):
            os.rmdir(SCRATCH)
    print(f"Y_OK cuentas={len(accounts)} kernels={len(particiones)} jobs={sum(len(p['jobs']) for p in particiones)} "
          f"{'DRY-RUN sin escribir' if args.dry_run else 'generados'} SIN PUSH")

if __name__ == "__main__":
    main()
