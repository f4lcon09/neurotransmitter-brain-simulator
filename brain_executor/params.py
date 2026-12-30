"""Parameters with provenance, and scenario files.

Every number lives in scenarios/*.json as
{value, low, high, label, source, note}. Nothing numeric is hardcoded in the model.
"""
import json
import math
from dataclasses import dataclass
from pathlib import Path

SCENARIO_DIR = Path(__file__).parent / "scenarios"
LABELS = {"full text", "passages", "abstract only", "hypothesis"}
UNCERTAIN = {"abstract only", "hypothesis"}
NAMES = {
    "A", "B", "a", "b", "a_long", "C", "C1", "C2", "C3", "C4", "zeta_max",
    "theta", "r0", "r1", "r2", "p_mean", "p_sd", "alpha", "beta", "k_receptor",
}
ISP = {"isp_rho", "isp_tau", "isp_bound", "c4_min"}  # inhibitory plasticity: all or none
OPTIONAL = ISP | {"velocity_m_s"}  # conduction delays
GROUPS = ("reference", "experimental", "mechanism", "substance", "condition", "age", "state")


@dataclass(frozen=True)
class Param:
    value: float
    low: float
    high: float
    label: str
    source: str
    note: str = ""

    def __post_init__(self):
        if not all(math.isfinite(x) for x in (self.low, self.value, self.high)):
            raise ValueError("value, low and high must be finite numbers")
        if not self.low <= self.value <= self.high:
            raise ValueError(f"value {self.value} outside [{self.low}, {self.high}]")
        if self.label not in LABELS:
            raise ValueError(f"unknown evidence label: {self.label!r}")
        if self.label != "hypothesis" and not self.source.startswith("https://doi.org/"):
            raise ValueError("a sourced parameter needs a DOI link")

    @property
    def uncertain(self):
        return self.label in UNCERTAIN


@dataclass(frozen=True)
class Scenario:
    name: str
    title_pt: str
    title_en: str
    caveat_pt: str
    caveat_en: str
    params: dict
    group: str
    direction_read: str  # how the source of the DIRECTION was read; sizes are always hypotheses
    sources: tuple

    def values(self):
        return {k: p.value for k, p in self.params.items()}

    def uncertain(self):
        return {k: p for k, p in self.params.items() if p.uncertain}


def scenario_names():
    return sorted(p.stem for p in SCENARIO_DIR.glob("*.json"))


def load_scenario(name):
    if name not in scenario_names():
        raise ValueError(f"unknown scenario {name!r}; available: {scenario_names()}")
    raw = json.loads((SCENARIO_DIR / f"{name}.json").read_text(encoding="utf-8"))
    params = dict(load_scenario(raw["extends"]).params) if "extends" in raw else {}
    params.update({k: Param(**v) for k, v in raw["params"].items()})
    extra = set(params) - NAMES
    if not NAMES <= set(params) or not extra <= OPTIONAL or (extra & ISP and not ISP <= extra):
        raise ValueError(f"{name}: wrong parameter set {sorted(set(params) ^ NAMES)}")
    if raw["group"] not in GROUPS or raw["direction_read"] not in LABELS:
        raise ValueError(f"{name}: unknown group or evidence label")
    texts = {k: raw[k] for k in ("title_pt", "title_en", "caveat_pt", "caveat_en")}
    return Scenario(name=name, params=params, group=raw["group"], direction_read=raw["direction_read"], sources=tuple(raw["sources"]), **texts)


ISP_FILE = Path(__file__).parent / "isp_params.json"


def load_isp():
    """Parameters of the optional inhibitory plasticity (experiment 004): {name: Param}."""
    return {k: Param(**v) for k, v in json.loads(ISP_FILE.read_text(encoding="utf-8")).items()}
