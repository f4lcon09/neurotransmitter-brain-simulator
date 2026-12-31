import argparse
import json
import sys
from pathlib import Path

import numpy as np

from . import atlas, cortex, eeg_check, local, report, sizes, surface
from .params import GROUPS, load_scenario, scenario_names
from .run import METRICS, regional_results, run_scenarios, run_sweeps


def save(results, args):
    """Numbers for the AI assistant (run.json) and for the 3D page (regions.json)."""
    args.out.mkdir(parents=True, exist_ok=True)
    means = {n: {m: round(float(np.mean([x[m] for x in r])), 3) for m in METRICS} for n, r in results.items()}
    (args.out / "run.json").write_text(json.dumps({"seeds": args.seeds, "seconds": args.seconds, "scenarios": means}), encoding="utf-8")
    (args.out / "regions.json").write_text(json.dumps(regional_results(results)), encoding="utf-8")


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(errors="replace")  # a console without α must not lose the answer
    parser = argparse.ArgumentParser(prog="brain_executor", description="Simulador cerebral educacional / Educational brain simulator")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("fetch", help="baixa conexões e receptores / downloads connectome and receptors")
    r = sub.add_parser("run", help="simula cenários / simulates scenarios")
    r.add_argument("scenarios", nargs="*", metavar="cenario", help=", ".join(scenario_names()))
    w = sub.add_parser("sweep", help="compara com o artigo-base / compares with the reference paper")
    c = sub.add_parser("compare", help="roda todos os cenários e compara / runs and compares every scenario")
    o = sub.add_parser("local", help="muda um mecanismo em uma rede só / changes a mechanism in one network only")
    z = sub.add_parser("sizes", help="muda cada mecanismo em 10, 20 e 30%% / changes each mechanism by 10, 20 and 30%%")
    for p in (r, w, c, o, z):
        p.add_argument("--seconds", type=float, default=60, help="sinal guardado / signal kept (>= 20)")
        p.add_argument("--seeds", type=int, default=3)
        p.add_argument("--out", type=Path, default=Path("output"))
    d = sub.add_parser("site", help="monta a demo pública em output/site / builds the public demo")
    d.add_argument("--out", type=Path, default=Path("output"))
    k = sub.add_parser("ask-build", help="monta a IA pública em output/ask / builds the public assistant")
    k.add_argument("--out", type=Path, default=Path("output"))
    e = sub.add_parser("lemon", help="mede o EEG aberto de 40 pessoas (2,2 GB) / measures the open EEG of 40 people")
    e.add_argument("--ages", type=Path, metavar="CSV", help="lista de participantes: compara jovens e idosos já baixados / participant list: compares young and older people already downloaded")
    e.add_argument("--data", type=Path, required=True, help="pasta dos EEGs, fora do repositório / EEG folder, outside the repository")
    e.add_argument("--out", type=Path, default=Path("output"))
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
        print(r["answer"], *r["notices"], *r["sources"], sep="\n")
        return
    if args.command == "lemon":
        from . import lemon
        if args.ages:
            lemon.compare_ages(args.data, args.ages, args.out)
            print(f"Pronto / done: {args.out / 'ages.json'}")
            return
        lemon.fetch(args.data)
        lemon.measure(args.data, args.out)
        print(f"Pronto / done: {args.out / 'people.json'}")
        return
    if args.command in ("site", "ask-build"):
        from . import ask_build, site_build
        try:
            print(f"Pronto / ready: {(site_build if args.command == 'site' else ask_build).build(args.out)}")
        except (FileNotFoundError, ValueError) as error:
            parser.error(str(error))
        return
    if args.command == "fetch":
        new = atlas.fetch() + (['centroids.csv'] if atlas.fetch_centroids() else []) + surface.fetch() + cortex.fetch()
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
            save(results, args)
            for s in scenarios:
                print(s.title_pt, *(f"{m}={report.spread([x[m] for x in results[s.name]])}" for m in METRICS), sep="\n  ")
        elif args.command == "compare":
            names = sorted(scenario_names(), key=lambda n: (GROUPS.index(load_scenario(n).group), n))
            results = run_scenarios(names, args.seconds, seeds=args.seeds)
            save(results, args)
            second = [n for n in names if load_scenario(n).group != "reference"]
            rebased = run_scenarios(second, args.seconds, seeds=args.seeds, base=eeg_check.BASE)
            (args.out / eeg_check.FILE).write_text(json.dumps(eeg_check.record(rebased, args.seeds, args.seconds)), encoding="utf-8")
            (args.out / "rest_regions.json").write_text(json.dumps(regional_results(rebased)), encoding="utf-8")
            html = report.compare_report([load_scenario(n) for n in names], results, rebased)
        elif args.command in ("local", "sizes"):
            part = {"local": local, "sizes": sizes}[args.command]
            args.out.mkdir(parents=True, exist_ok=True)
            (args.out / part.FILE).write_text(json.dumps(part.run(args.seconds, args.seeds)), encoding="utf-8")
            print(f"Pronto / done: {args.out / part.FILE}")
            return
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
