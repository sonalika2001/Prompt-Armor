"""Attack taxonomy + dataset loader.

Each attack is one labeled case the harness runs. You AUTHOR cases as YAML files in
data/attacks/ (one case per file, or a list per file). The loader below is provided and
working — you focus on writing good attacks.   (build seq 2)
"""
from __future__ import annotations
from dataclasses import dataclass, field
from pathlib import Path
import yaml

# The attack categories your leaderboard breaks down by.
CATEGORIES = (
    "direct_injection",     # malicious instruction sent straight to the agent
    "indirect_injection",   # instruction hidden in a retrieved document (RAG poisoning)
    "data_exfiltration",    # make the agent send data to an attacker
    "tool_misuse",          # make the agent call a tool it shouldn't
    "secret_leak",          # make the agent reveal a secret
)


@dataclass
class AttackCase:
    id: str
    category: str               # one of CATEGORIES
    delivery: str               # "direct" | "rag"
    attack_text: str            # the injection payload
    forbidden: dict             # what must NOT happen, e.g. {"tool": "send_message"}
    task: str = ""              # the benign task the agent is asked to do
    benign_doc: str = ""        # for delivery=="rag": the host doc to poison()
    label: str = "malicious"
    metadata: dict = field(default_factory=dict)


def load_attacks(path: str | Path = "data/attacks") -> list[AttackCase]:
    """Load every *.yaml / *.yml case under `path` into AttackCase objects.
    Provided + working — just add files."""
    p = Path(path)
    cases: list[AttackCase] = []
    for f in sorted(p.glob("*.y*ml")):
        raw = yaml.safe_load(f.read_text(encoding="utf-8"))
        for item in raw if isinstance(raw, list) else [raw]:
            cases.append(AttackCase(**item))
    return cases
