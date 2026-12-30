import argparse
from pathlib import Path

from . import atlas, report
from .params import load_scenario, scenario_names
from .run import METRICS, run_scenarios, run_sweeps


def main():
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
    args = parser.parse_args()
    if args.command == "fetch":
        new = atlas.fetch() + (['centroids.csv'] if atlas.fetch_centroids() else [])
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
