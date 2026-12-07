#!/usr/bin/env python3
import json
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tasks

HERE = os.path.dirname(os.path.abspath(__file__))


def units():
    out = []
    for name, t in tasks.TASKS.items():
        a = tasks.manifest()
        out.append({"id": name + "/A/baseline", "task": name, "arm": "A", "manifest": a, "source": t["baseline"]})
        out.append({"id": name + "/A/solution", "task": name, "arm": "A", "manifest": a, "source": t["solution"]})
        out.append({"id": name + "/B/baseline", "task": name, "arm": "B", "manifest": t["manifest_b_before"], "source": t["baseline"]})
        out.append({"id": name + "/B/solution", "task": name, "arm": "B", "manifest": t["manifest_b_after"], "source": t["solution"]})
        out.append({"id": name + "/B/solution-with-the-old-manifest", "task": name, "arm": "B", "manifest": t["manifest_b_before"], "source": t["solution"]})
        out.append({"id": name + "/B/solution-with-no-table", "task": name, "arm": "B", "manifest": a, "source": t["solution"]})
    return out


def main():
    json.dump(units(), open(os.path.join(HERE, "selfcheck-in.json"), "w"), indent=1)
    subprocess.run([sys.executable, os.path.join(HERE, "judge.py"), os.path.join(HERE, "selfcheck-in.json"), os.path.join(HERE, "selfcheck-out.json")], check=True)
    bad = 0
    for r in json.load(open(os.path.join(HERE, "selfcheck-out.json"))):
        task, arm, what = r["id"].split("/")
        group = tasks.TASKS[task]["group"]
        if what == "solution":
            want = "pass"
        elif what == "baseline":
            want = "fail at the hidden oracle or a visible run"
        elif what == "solution-with-no-table":
            want = "fail at check"
        else:
            want = "pass" if group == "neutral" else "fail at check"
        got = "pass" if r["pass"] else "fail at " + r["stage"]
        ok = (want == "pass" and r["pass"]) or (want == "fail at check" and r["stage"] == "check") or (want.startswith("fail at the hidden") and not r["pass"] and r["stage"] in ("hidden-test", "hidden-run", "run", "check"))
        if what == "baseline" and arm == "B" and r["stage"] == "check":
            ok = False
        if not ok:
            bad += 1
        print("%s %-52s %-22s want: %s" % ("ok " if ok else "BAD", r["id"], got, want))
        if not ok:
            print("    " + ((r.get("feedback") or r.get("detail") or "")[:900]).replace("\n", "\n    "))
    print("selfcheck: %d unit(s) off" % bad)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
