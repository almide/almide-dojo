#!/usr/bin/env python3
import collections
import json
import sys


def load(paths):
    last = {}
    for path in paths:
        for line in open(path, encoding="utf-8"):
            row = json.loads(line)
            last[row["id"]] = row
    return list(last.values())


def rate(rows):
    return sum(1 for r in rows if r["pass"]), len(rows)


def main():
    rows = load(sys.argv[1:])
    models = sorted({r["model"] for r in rows})
    groups = ["adds", "removes", "neutral"]
    print("| model | arm | run | passed | adds | removes | neutral | first attempt | stopped at |")
    print("|---|---|---|---|---|---|---|---|---|")
    totals = collections.defaultdict(dict)
    for model in models + ["all"]:
        for arm in ("A", "B"):
            for run in sorted({r["run"] for r in rows}):
                sel = [r for r in rows if (model == "all" or r["model"] == model) and r["arm"] == arm and r["run"] == run]
                if not sel:
                    continue
                p, n = rate(sel)
                totals[(model, arm)][run] = (p, n)
                by_group = " | ".join("%d/%d" % rate([r for r in sel if r["group"] == g]) for g in groups)
                first = sum(1 for r in sel if r["pass"] and r["attempt"] == 1)
                stages = collections.Counter(r["stage"] for r in sel if not r["pass"])
                stopped = ", ".join("%s %d" % (k, v) for k, v in sorted(stages.items())) or "—"
                print("| %s | %s | %d | %d/%d | %s | %d | %s |" % (model, arm, run, p, n, by_group, first, stopped))
    print()
    for model in models + ["all"]:
        a, b = totals.get((model, "A"), {}), totals.get((model, "B"), {})
        if not a or not b:
            continue
        spread = max(abs(a[1][0] - a[2][0]) if len(a) > 1 else 0, abs(b[1][0] - b[2][0]) if len(b) > 1 else 0)
        mean_a = sum(p for p, _ in a.values()) / len(a)
        mean_b = sum(p for p, _ in b.values()) / len(b)
        n = next(iter(a.values()))[1]
        drop = mean_a - mean_b
        verdict = "withdraw" if drop > spread else "keep"
        print("%s: without the table %.1f/%d, with it %.1f/%d, drop %.1f, largest difference between two runs of one arm %d -> %s" % (model, mean_a, n, mean_b, n, drop, spread, verdict))


if __name__ == "__main__":
    main()
