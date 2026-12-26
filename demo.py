"""Quant-Grade / Mission Kernel | Offline teaching edition, Python 3.11+."""
import argparse
import json
from pathlib import Path


def evaluate(receipts):
    plan = {"S1": "allow", "S2": "refuse"}
    seen, final = {}, {}
    collisions = 0
    for receipt, scenario, decision in receipts:
        if receipt in seen:
            collisions += seen[receipt] != (scenario, decision)
            continue
        seen[receipt] = (scenario, decision)
        if scenario not in plan or decision not in ("allow", "refuse", "pending"):
            collisions += 1
        elif decision != "pending":
            if scenario in final:
                collisions += 1
            else:
                final[scenario] = decision
    errors = sum(plan[k] != value for k, value in final.items())
    checks = [
        ("Schedule", f"{len(final)} / {len(plan)} settled", len(final) == len(plan)),
        ("Unique receipts", str(len(seen)), True),
        ("Record collisions", str(collisions), collisions == 0),
        ("Wrong decisions", str(errors), errors == 0),
    ]
    if collisions or errors:
        return ("Quarantine" if collisions else "Mismatch"), checks
    return ("Passed" if len(final) == len(plan) else "Incomplete"), checks


def cases():
    return json.loads(Path(__file__).with_name("cases.json").read_text(encoding="utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, help="a JSON object with the named inputs for one case")
    args = parser.parse_args()
    runs = cases() if not args.input else [
        {"title": "Custom", "input": json.loads(args.input.read_text(encoding="utf-8"))}
    ]
    for case in runs:
        answer, rows = evaluate(**case["input"])
        print(f"\n{case['title']} | {answer}")
        for key, value, ok in rows:
            print(f"  {key:24} {value}  [{'OK' if ok else 'CHECK'}]")


if __name__ == "__main__":
    main()
