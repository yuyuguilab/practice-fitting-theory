#!/usr/bin/env python3
"""Cohen's kappa for the pre-registered 20% blind re-coding (16 works x 10 decisions).

Inputs (both in this directory):
  corpus_v1.csv           the original coding (coder 1)
  kappa_recoding_v1.json  the second coder's decisions; the 16 sampled works are split
                          over the lists ``coder_A_output`` (first eight) and
                          ``coder_B_output`` (last eight)

Run from anywhere:  python3 analysis/kappa_recoding_compute.py

Prints the per-field kappa, the two pooled families (stance axes, dimension axes),
the overall value against the pre-registered 0.70 threshold, and every disagreement
with its direction, including the disagreements that cross an explicit/absent line.
"""
import csv
import json
import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
FIELDS = ["A1", "A2"] + [f"D{i}" for i in range(1, 9)]


def cohen_kappa(a, b):
    assert len(a) == len(b) and len(a) > 0
    n = len(a)
    po = sum(1 for x, y in zip(a, b) if x == y) / n
    cats = set(a) | set(b)
    ca, cb = Counter(a), Counter(b)
    pe = sum((ca[c] / n) * (cb[c] / n) for c in cats)
    if pe == 1.0:
        return (1.0 if po == 1.0 else 0.0), po, pe
    return (po - pe) / (1 - pe), po, pe


def vector(record):
    return [record["A1"], record["A2"]] + list(record["D"])


def main():
    with open(os.path.join(HERE, "corpus_v1.csv"), encoding="utf-8") as f:
        original = {r["work_id"]: r for r in csv.DictReader(f)}
    with open(os.path.join(HERE, "kappa_recoding_v1.json"), encoding="utf-8") as f:
        data = json.load(f)
    second = {item["work_id"]: item for item in data["coder_A_output"] + data["coder_B_output"]}
    works = list(data["sample"])

    if len(works) != 16 or any(w not in original or w not in second for w in works):
        print("Expected 16 sampled works present in both codings; aborting.", file=sys.stderr)
        sys.exit(1)

    by_field = {name: [] for name in FIELDS}
    all_pairs, disagreements = [], []
    for w in works:
        first, re_coded = vector(original[w]), vector(second[w])
        for name, x, y in zip(FIELDS, first, re_coded):
            by_field[name].append((x, y))
            all_pairs.append((x, y))
            if x != y:
                disagreements.append((w, name, x, y))

    print(f"{'field':<8}{'kappa':>8}{'po':>8}{'pe':>8}   coded (original / second)")
    for name, pairs in by_field.items():
        a = [x for x, _ in pairs]
        b = [y for _, y in pairs]
        k, po, pe = cohen_kappa(a, b)
        print(f"{name:<8}{k:>8.3f}{po:>8.3f}{pe:>8.3f}   {sum(x != '-' for x in a)} / {sum(y != '-' for y in b)}")

    families = {
        "stance axes pooled": by_field["A1"] + by_field["A2"],
        "dimension axes pooled": [p for i in range(1, 9) for p in by_field[f"D{i}"]],
    }
    for label, pairs in families.items():
        k, po, _ = cohen_kappa([x for x, _ in pairs], [y for _, y in pairs])
        print(f"{label}: kappa = {k:.3f} (po = {po:.3f}, n = {len(pairs)})")

    k, po, _ = cohen_kappa([x for x, _ in all_pairs], [y for _, y in all_pairs])
    print(f"\noverall kappa = {k:.3f} (po = {po:.3f}, decisions = {len(all_pairs)}; "
          f"pre-registered threshold 0.70: {'met' if k >= 0.70 else 'not met'})")

    kinds = Counter((x, y) for _, _, x, y in disagreements)
    print(f"\ndisagreements ({len(disagreements)}), by direction (original -> second):")
    for (x, y), n in sorted(kinds.items(), key=lambda item: -item[1]):
        print(f"  {x} -> {y}: {n}")
    crossings = [(w, name, x, y) for w, name, x, y in disagreements if {x, y} == {"-", "E"}]
    print(f"disagreements crossing an explicit/absent line: {len(crossings)}")
    for w, name, x, y in crossings:
        print(f"  {w} {name}: {x} -> {y}")
    print("second coder's D8-explicit count in the sample: "
          f"{sum(1 for w in works if second[w]['D'][7] == 'E')}/{len(works)}")
    print(f"second-coder access to the sampled works: {dict(Counter(second[w].get('access') for w in works))}")


if __name__ == "__main__":
    main()
