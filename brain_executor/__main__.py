import argparse
import json
import sys
from pathlib import Path

import numpy as np

from . import atlas, report, surface
from .params import load_scenario, scenario_names
from .run import METRICS, regional_results, run_scenarios, run_sweeps


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(errors="replace")  # a console without α must not lose the answer
    parser = argparse.ArgumentParser(prog="brain_executor", description="Simulador cerebral educacional / Educational brain simulator")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("fetch", help="baixa conexões e receptores / downloads connectome and receptors")
    r = sub.add_parser("run", help="simula cenários / simulates scenarios")
    r.add_argument("scenarios", nargs="*", metavar="cenario", help=", ".join(scenario_names()))
    w = sub.add_parser("sweep", help="compara com o artigo-base / compares with the reference paper")
    for p in (r, w):
        p.add_argument("--seconds", type=float, default=60, help="sinal guardado / signal kept (>= 20)")
        p.add_argument("--seeds", type=int, default=3)
        p.add_argument("--out", type=Path, default=Path("output"))
    q = sub.add_parser("ask", help="pergunta à IA (Groq) / asks the AI (Groq)")
    q.add_argument("question")
    q.add_argument("--lang", choices=("pt", "en"), default="pt")
    p = sub.add_parser("serve", help="abre a página local: cérebro 3D e IA / opens the local page: 3D brain and AI")
    p.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()
    if args.command == "serve":
        from .server import serve
        try:
            return serve(args.port)
        except (OSError, OverflowError):
            parser.error(f"porta {args.port} ocupada ou inválida / port {args.port} busy or invalid")
    if args.command == "ask":
        from .assistant import AssistantError, ask
        try:
            r = ask(args.question, args.lang)
        except AssistantError as error:
            parser.error(str(error))
        print(r["answer"], *r["caveats"], *r["sources"], sep="\n")
        if r["unknown_links"]:
            print("Links fora do nosso material / links not in our material:", *r["unknown_links"])
        return
    if args.command == "fetch":
        new = atlas.fetch() + (['centroids.csv'] if atlas.fetch_centroids() else []) + surface.fetch()
        print(f"Baixados / downloaded: {', '.join(new) or 'nada novo / nothing new'} ({atlas.DATA_DIR})")
        return
    if args.seconds < 20 or args.seeds < 1:
        parser.error("--seconds >= 20, --seeds >= 1")
    try:
        atlas.connectome()
        if args.command == "run":
            scenarios = [load_scenario(n) for n in dict.fromkeys(args.scenarios or ["typical"])]
            if len(scenarios) > 3:
                parser.error("no máximo 3 cenários / at most 3 scenarios")
            results = run_scenarios([s.name for s in scenarios], args.seconds, seeds=args.seeds)
            html = report.scenario_report(scenarios, results)
            args.out.mkdir(parents=True, exist_ok=True)
            means = {n: {m: round(float(np.mean([x[m] for x in r])), 3) for m in METRICS} for n, r in results.items()}
            (args.out / "run.json").write_text(json.dumps(means), encoding="utf-8")  # read by the AI assistant
            (args.out / "regions.json").write_text(json.dumps(regional_results(results)), encoding="utf-8")  # read by the 3D page
            for s in scenarios:
                print(s.title_pt, *(f"{m}={report.spread([x[m] for x in results[s.name]])}" for m in METRICS), sep="\n  ")
        else:
            html = report.sweep_report(run_sweeps(duration=args.seconds, seeds=args.seeds))
    except (FileNotFoundError, ValueError) as error:
        parser.error(str(error))
    args.out.mkdir(parents=True, exist_ok=True)
    path = args.out / f"{args.command}.html"
    path.write_text(html, encoding="utf-8")
    print(f"Relatório / report: {path}")


if __name__ == "__main__":
    main()
