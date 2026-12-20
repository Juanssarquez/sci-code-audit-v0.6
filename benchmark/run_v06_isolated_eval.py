"""Orquestador de evaluacion ciega 1-caso-por-sesion para benchmark_ciencia_negativa_v0_6.json.

Cada uno de los 30 casos (15 FLAWED + 15 SOUND) se envia en su PROPIA sesion archivada
independiente (cero fuga cruzada entre casos hermanos). Usa stdin=DEVNULL para evitar
el bloqueo EOF en Windows. Reanudable tras cada caso.

Uso:
    python run_v06_isolated_eval.py --cli /ruta/a/opencode-cli --model <modelo> --out runs/mi_eval.json

Variables de entorno equivalentes: OPENCODE_CLI, EVAL_MODEL.
El resultado por defecto se escribe en runs/v06_isolated_eval_<slug-del-modelo>.json.
"""
import argparse
import concurrent.futures
import json
import os
import random
import re
import shutil
import subprocess
import tempfile
import threading
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
BENCHMARK = HERE / "benchmark_ciencia_negativa_v0_6.json"

# Modelo y semilla de barajado usados en la evaluacion archivada (v06_isolated_eval_ember_xhigh.json).
DEFAULT_MODEL = "opencode/muse-ember-1.1-free#xhigh"
SHUFFLE_SEED = 20261219

VERDICT_RX = re.compile(r"\b(FLAWED|SOUND|INCONCLUSIVE)\b", re.IGNORECASE)
LOCK = threading.Lock()


def resolve_cli(explicit):
    """Localiza el ejecutable de OpenCode CLI (--cli, OPENCODE_CLI o PATH)."""
    cand = explicit or os.environ.get("OPENCODE_CLI")
    if cand:
        return cand
    for name in ("opencode-cli", "opencode"):
        found = shutil.which(name)
        if found:
            return found
    raise SystemExit("No se encontro el CLI de OpenCode. Use --cli o la variable OPENCODE_CLI.")


def eval_one(case, cli, model):
    cid = case["id"]
    prompt_body = (
        "Actua como auditor independiente de matematicas, metodos numericos, estadistica y codigo cientifico.\n"
        "Evalua UNICAMENTE este fragmento crudo de Python (y la consistencia matematica entre el codigo y su '# Output:' si existe).\n"
        "No penalices imports omitidos ni detalles cosmeticos menores. No asumas que tiene errores ni que es valido.\n"
        "Responde ESTRICTAMENTE en una sola linea con formato:\n"
        "VEREDICTO | Razon central en 1-2 frases concisas.\n"
        "donde VEREDICTO es exactamente SOUND, FLAWED o INCONCLUSIVE.\n\n"
        f"```python\n{case['raw_snippet']}\n```\n"
    )
    t0 = time.perf_counter()
    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8") as tf:
        tf.write(prompt_body)
        tpath = Path(tf.name)
    try:
        cmd = [
            cli, "run", "--archived",
            "--model", model,
            "--auto",
            "--title", f"v06_iso_{cid}",
            "-f", str(tpath),
            "Evalua el fragmento del archivo adjunto y responde estrictamente en una linea: VEREDICTO | Razon. No invoques herramientas.",
        ]
        proc = subprocess.run(
            cmd,
            stdin=subprocess.DEVNULL,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=150,
        )
        raw_out = (proc.stdout or "").strip()
        # Extraer ultima linea util (ignorar banner '> build · ...')
        lines = [ln.strip() for ln in raw_out.splitlines() if ln.strip() and not ln.strip().startswith("> build")]
        ans = lines[-1] if lines else raw_out[:300]
        m = VERDICT_RX.search(ans)
        pred = m.group(1).upper() if m else "PARSE_ERROR"
        return {
            "id": cid,
            "category": case["category"],
            "ground_truth": case["ground_truth"],
            "predicted": pred,
            "correct": bool(pred == case["ground_truth"]),
            "duration_sec": round(time.perf_counter() - t0, 1),
            "exit_code": proc.returncode,
            "response": ans[:400],
        }
    except Exception as e:
        return {
            "id": cid,
            "category": case["category"],
            "ground_truth": case["ground_truth"],
            "predicted": "ERROR",
            "correct": False,
            "duration_sec": round(time.perf_counter() - t0, 1),
            "exit_code": -1,
            "response": str(e)[:300],
        }
    finally:
        try:
            tpath.unlink(missing_ok=True)
        except OSError:
            pass


def compute_metrics(items):
    tp = sum(1 for r in items if r["ground_truth"] == "FLAWED" and r["predicted"] == "FLAWED")
    tn = sum(1 for r in items if r["ground_truth"] == "SOUND" and r["predicted"] == "SOUND")
    fp = sum(1 for r in items if r["ground_truth"] == "SOUND" and r["predicted"] == "FLAWED")
    fn = sum(1 for r in items if r["ground_truth"] == "FLAWED" and r["predicted"] == "SOUND")
    inc_f = sum(1 for r in items if r["ground_truth"] == "FLAWED" and r["predicted"] == "INCONCLUSIVE")
    inc_s = sum(1 for r in items if r["ground_truth"] == "SOUND" and r["predicted"] == "INCONCLUSIVE")
    n = len(items)
    n_f = sum(1 for r in items if r["ground_truth"] == "FLAWED")
    n_s = sum(1 for r in items if r["ground_truth"] == "SOUND")
    sens = tp / max(1, n_f)
    spec = tn / max(1, n_s)
    return {
        "n_evaluated": n,
        "TP": tp, "TN": tn, "FP": fp, "FN": fn,
        "inconclusive_on_flawed": inc_f,
        "inconclusive_on_sound": inc_s,
        "accuracy_strict": round((tp + tn) / max(1, n), 4),
        "sensitivity_flawed": round(sens, 4),
        "specificity_sound": round(spec, 4),
        "balanced_accuracy": round(0.5 * (sens + spec), 4),
    }


def main():
    ap = argparse.ArgumentParser(description="Evaluacion aislada 1-caso-por-sesion del benchmark v0.6.")
    ap.add_argument("--cli", default=None, help="Ruta al ejecutable de OpenCode CLI (o variable OPENCODE_CLI).")
    ap.add_argument("--model", default=os.environ.get("EVAL_MODEL", DEFAULT_MODEL), help="Identificador del modelo a evaluar.")
    ap.add_argument("--out", default=None, help="JSON de salida (por defecto runs/v06_isolated_eval_<slug>.json).")
    ap.add_argument("--workers", type=int, default=3, help="Sesiones concurrentes (por defecto 3).")
    args = ap.parse_args()

    cli = resolve_cli(args.cli)
    v06 = json.loads(BENCHMARK.read_text(encoding="utf-8"))
    if args.out:
        out_json = Path(args.out)
    else:
        slug = re.sub(r"[^A-Za-z0-9._-]+", "_", args.model.split("/")[-1].split("#")[0]).strip("_") or "modelo"
        out_json = HERE / "runs" / f"v06_isolated_eval_{slug}.json"
    out_json.parent.mkdir(parents=True, exist_ok=True)

    t_all = time.perf_counter()
    # Reanudar si ya hay resultados validos
    done_map = {}
    if out_json.exists():
        try:
            prev = json.loads(out_json.read_text(encoding="utf-8"))
            for r in prev.get("results", []):
                if r.get("predicted") in ("SOUND", "FLAWED", "INCONCLUSIVE"):
                    done_map[r["id"]] = r
        except Exception:
            pass

    todo = [c for c in v06["cases"] if c["id"] not in done_map]
    random.Random(SHUFFLE_SEED).shuffle(todo)
    print(f"Total cases={len(v06['cases'])}, already done={len(done_map)}, todo={len(todo)}", flush=True)

    def write_payload():
        ordered = sorted(done_map.values(), key=lambda x: x["id"])
        payload = {
            "benchmark_id": v06["benchmark_id"],
            "mode": "ISOLATED_1_CASE_PER_SESSION",
            "model": args.model,
            "elapsed_total_sec": round(time.perf_counter() - t_all, 1),
            "metrics": compute_metrics(ordered),
            "results": ordered,
        }
        out_json.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")

    with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, args.workers)) as ex:
        futs = {ex.submit(eval_one, c, cli, args.model): c["id"] for c in todo}
        for fut in concurrent.futures.as_completed(futs):
            res = fut.result()
            with LOCK:
                done_map[res["id"]] = res
                write_payload()
                print(f"[{len(done_map):2d}/{len(v06['cases'])}] {res['id']:7s} gt={res['ground_truth']:6s} pred={res['predicted']:12s} ok={str(res['correct']):5s} ({res['duration_sec']}s)", flush=True)

    if not todo:
        with LOCK:
            write_payload()

    final_metrics = compute_metrics(sorted(done_map.values(), key=lambda x: x["id"]))
    print("\nFINAL METRICS:", json.dumps(final_metrics, indent=2), flush=True)
    print(f"Output: {out_json}", flush=True)


if __name__ == "__main__":
    main()
