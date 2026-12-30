"""Does a scenario about people move the simulated rhythms the way published EEG studies do?

Compares DIRECTIONS only, always from `rest-experimental`. Agreement does not validate a
scenario: the size of every change is ours, and one mechanism can match several conditions.
"""
import json
from pathlib import Path

import numpy as np

from .run import scenario_values

BASE = "rest-experimental"
FILE = "eeg.json"
EXPECTED = {name: entry for entry in json.loads((Path(__file__).parent / "eeg_expected.json").read_text(encoding="utf-8"))
            for name in entry["scenarios"]}
METRICS = ("peak_hz", "delta_pct", "theta_pct", "alpha_pct", "beta_pct", "gamma_pct")
# Smaller changes count as "almost none". Our choice: Hz, and percentage points of a band's share.
SMALLEST = {"peak_hz": 0.2} | dict.fromkeys(METRICS[1:], 1.0)

NAMES = {"peak_hz": ("ritmo principal", "peak rhythm"), "delta_pct": ("ondas lentas (delta)", "slow waves (delta)"),
         "theta_pct": ("teta", "theta"), "alpha_pct": ("alfa", "alpha"), "beta_pct": ("beta", "beta"), "gamma_pct": ("gama", "gamma")}
STATUS = {"agrees": ("Concorda com a direção dos estudos de EEG", "Agrees with the direction in EEG studies"),
          "partly": ("Concorda em parte com a direção dos estudos de EEG", "Partly agrees with the direction in EEG studies"),
          "disagrees": ("Discorda dos estudos de EEG: o padrão publicado não aparece", "Disagrees with EEG studies: the published pattern does not appear"),
          "unclear": ("Sem direção clara para comparar com estudos de EEG", "No clear direction to compare with EEG studies")}
RESULT = {"same": ("na mesma direção", "same direction"), "opposite": ("na direção contrária", "opposite direction"),
          "none": ("quase não mudou", "almost no change")}
WANTED = {"lower": ("menor", "lower"), "higher": ("maior", "higher")}


def verdict(name, runs, reference):
    """{status, items} from {metric: [one value per repetition]}, or None if nothing is expected of the scenario."""
    if name not in EXPECTED:
        return None
    items = []
    for m, wanted in EXPECTED[name]["checks"].items():
        a, b = runs[m], reference[m]
        change = float(np.mean(a) - np.mean(b))
        apart = min(a) > max(b) or max(a) < min(b)
        moved = apart and abs(change) >= SMALLEST[m]
        result = "none" if not moved else "same" if (change > 0) == (wanted == "higher") else "opposite"
        items.append({"metric": m, "wanted": wanted, "before": float(np.mean(b)), "after": float(np.mean(a)), "result": result})
    same, opposite = (sum(i["result"] == r for i in items) for r in ("same", "opposite"))
    status = "unclear" if not items else "agrees" if same == len(items) else "partly" if same > opposite else "disagrees"
    return {"status": status, "items": items}


def describe(name, v, lang="pt"):
    """The verdict in plain words, with the numbers behind it."""
    k = 0 if lang == "pt" else 1
    number = lambda x, m: (f"{x:.1f}".replace(".", ",") if k == 0 else f"{x:.1f}") + (" Hz" if m == "peak_hz" else "%")
    parts = [("{}: {} nos estudos; na simulação, de {} para {} ({})" if k == 0 else "{}: {} in the studies; in the simulation, from {} to {} ({})").format(
        NAMES[i["metric"]][k], WANTED[i["wanted"]][k], number(i["before"], i["metric"]), number(i["after"], i["metric"]), RESULT[i["result"]][k]) for i in v["items"]]
    limit = ("Isso não valida o cenário. ", "This does not validate the scenario. ")[k] if v["status"] in ("agrees", "partly") else ""
    return STATUS[v["status"]][k] + ". " + limit + "".join(p[0].upper() + p[1:] + ". " for p in parts) + EXPECTED[name]["note_" + lang]


def record(results, seeds, seconds):
    """What `compare` saves: each repetition, and the scenario numbers it was run with."""
    return {"seeds": seeds, "seconds": seconds, "scenarios": {
        n: {"values": scenario_values(n, BASE), "runs": {m: [round(r[m], 4) for r in runs] for m in (*METRICS, "sd_mv")}} for n, runs in results.items()}}


def saved(folder):
    """{scenario: verdict} from the last `compare`. Scenarios whose numbers changed since then are left out."""
    try:
        data = json.loads((Path(folder) / FILE).read_text(encoding="utf-8"))["scenarios"]
        fresh = {n: d["runs"] for n, d in data.items() if n in EXPECTED | {BASE: None} and d["values"] == scenario_values(n, BASE)}
        return {n: verdict(n, r, fresh[BASE]) for n, r in fresh.items() if n != BASE} if BASE in fresh else {}
    except (OSError, ValueError, KeyError, TypeError):
        return {}  # no `compare` yet
