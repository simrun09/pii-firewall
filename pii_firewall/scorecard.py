import json

from pii_firewall.detector import detect
from pii_firewall.hand_cases import hand_cases
from pii_firewall.fresh_cases import fresh_cases


def load_cases(path):
    cases = []
    with open(path) as f:
        for line in f:
            cases.append(json.loads(line))
    return cases


def as_key(finding):
    return (finding["type"], finding["start"], finding["end"])


def score(cases):
    caught = 0
    planted_total = 0
    found_total = 0
    missed = []
    false_alarms = []
    per_type = {}

    def bump(kind, field):
        per_type.setdefault(kind, {"planted": 0, "found": 0, "caught": 0})
        per_type[kind][field] += 1

    for case in cases:
        planted = set()
        for finding in case["expected"]:
            planted.add(as_key(finding))

        found = set()
        for finding in detect(case["text"]):
            found.add(as_key(finding))

        caught += len(planted & found)
        planted_total += len(planted)
        found_total += len(found)

        for key in planted:
            bump(key[0], "planted")
        for key in found:
            bump(key[0], "found")
        for key in planted & found:
            bump(key[0], "caught")

        for key in planted - found:
            missed.append((case["text"], key))
        for key in found - planted:
            false_alarms.append((case["text"], key))

    return {
        "recall": caught / planted_total,
        "precision": caught / found_total if found_total else 1.0,
        "caught": caught,
        "planted": planted_total,
        "found": found_total,
        "missed": missed,
        "false_alarms": false_alarms,
        "per_type": per_type,
    }


def report(name, result):
    print(f"=== {name} ===")
    print(f"Recall:    {result['recall']:.1%}  ({result['caught']} of {result['planted']} planted)")
    print(f"Precision: {result['precision']:.1%}  ({result['caught']} of {result['found']} found)")

    print(f"\n{'Type':<10}{'Recall':>8}{'Precision':>11}")
    for kind in sorted(result["per_type"]):
        counts = result["per_type"][kind]
        recall = counts["caught"] / counts["planted"] if counts["planted"] else 1.0
        precision = counts["caught"] / counts["found"] if counts["found"] else 1.0
        print(f"{kind:<10}{recall:>8.0%}{precision:>11.0%}")


if __name__ == "__main__":
    report("Factory set", score(load_cases("data/test_cases.jsonl")))
    report("Hand-written set", score(hand_cases()))
    report("Fresh set (not tuned against)", score(fresh_cases()))