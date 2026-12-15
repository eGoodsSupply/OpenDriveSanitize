"""ODS synthetic decision subset. Cannot execute or certify sanitization."""
import json
from hashlib import sha256
from pathlib import Path


def compute(n, budget, seed_hex, boundaries):
    """Section 6.2 address plan for small public fixtures only."""
    seed = bytes.fromhex(seed_hex)
    if (len(seed) != 32 or type(n) is not int or type(budget) is not int
            or min(n, budget) < 1 or min(n, budget) > 10000
            or any(type(b) is not int or not 0 <= b < n for b in boundaries)):
        return None
    k = min(n, budget)
    points = {0, n - 1, *boundaries}
    for i in range(k):
        lo, hi = i*n//k, (i+1)*n//k
        digest = sha256(seed + i.to_bytes(8, "big")).digest()
        points.add(lo + int.from_bytes(digest, "big") % (hi - lo))
    return sorted(points)


ZERO = {"HOST-ZERO", "WRITE-SAME-ZERO"}
COMMON = ZERO | {"SCSI-CE", "ATA-CE"}
SUPPORTED = {
    "HDD": COMMON | {"SCSI-OW", "ATA-OW"},
    "SSD": COMMON | {"SCSI-BE", "ATA-BE", "NVME-CE", "NVME-BE"},
}
MODES = ["STATUS", "SAMPLE", "FULL"]


def assess(d):
    tech, medium = d.get("technique"), d.get("medium")
    required, ceiling = d.get("required"), d.get("ceiling")
    execution = d.get("execution")
    mode, minimum = d.get("mode"), d.get("required_mode")
    gates = [d.get(k) for k in (
        "authority", "policy", "identity", "integrity", "coverage",
        "verified", "anomalies_resolved", "accepted", "mode_allowed")]
    if mode in ("SAMPLE", "FULL") or tech in ZERO:
        gates.append(d.get("readback"))
    ce = d.get("ce")
    if isinstance(tech, str) and tech.endswith("-CE"):
        gates.extend(ce if type(ce) is list and len(ce) == 5 else [None])
    if any(type(x) is not str for x in (tech, medium)):
        tech, medium = "", ""
    below = required == "Purge" and (tech in ZERO or ceiling == "Clear")
    if (execution == "FAILED" or below or any(x is False for x in gates)
            or d.get("readback") is False):
        decision = "FAILED"
    elif execution == "STOPPED":
        decision = "STOPPED"
    elif execution == "UNSUPPORTED" or (medium in SUPPORTED and tech
                                       and tech not in SUPPORTED[medium]):
        decision = "UNSUPPORTED"
    elif (medium not in SUPPORTED or tech not in SUPPORTED[medium]
          or execution != "SUCCEEDED" or required not in ("Clear", "Purge")
          or ceiling not in ("Clear", "Purge") or d.get("profile_qualified") is not True
          or d.get("fresh_terminal") is not True or not all(x is True for x in gates)
          or minimum not in MODES or mode not in MODES
          or MODES.index(mode) < MODES.index(minimum)
          or (tech in ZERO and mode == "STATUS")):
        decision = "INCONCLUSIVE"
    else:
        decision = "PASSED"
    passed = decision == "PASSED"
    certificate = "WITHHELD"
    if passed:
        certificate = "SIGNED" if d.get("signed") is True else "PENDING_SIGNATURE"
    return dict(decision=decision, assessed_method=required if passed else None,
                certificate=certificate,
                archive="ARCHIVED" if d.get("archived") is True else "PENDING_ARCHIVE")


def unique(pairs):
    d = dict(pairs)
    if len(d) != len(pairs):
        raise ValueError("duplicate JSON key")
    return d


def load(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)


def main():
    here = Path(__file__).resolve().parent
    suite = load(here / "vectors.json")
    example = load(here.parent / "docs/example.json")
    results = [(example["id"], assess(example["input"]), example["expected"])]
    for case in suite["cases"]:
        data = suite["base"] | case["patch"]
        results.append((case["id"], assess(data), case["expected"]))
    for probe in suite["probes"]:
        results.append((probe["id"], compute(*probe["args"]), probe["expected"]))
    if len({x[0] for x in results}) != len(results):
        raise ValueError("duplicate test id")
    for name, actual, expected in results:
        if json.dumps(actual, sort_keys=True) != json.dumps(expected, sort_keys=True):
            raise AssertionError((name, actual, expected))
    print(f"{len(results)} synthetic checks passed")


if __name__ == "__main__":
    main()
