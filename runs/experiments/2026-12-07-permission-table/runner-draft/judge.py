#!/usr/bin/env python3
import concurrent.futures
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tasks

HOME = os.path.expanduser("~")
BIN = {"A": os.path.join(HOME, "almide-armA-bin"), "B": os.path.join(HOME, "almide-armB-bin")}
LIMIT = 3000


def clean_env(extra):
    env = {"PATH": os.environ.get("PATH", "/usr/bin:/bin"), "HOME": HOME, "NO_COLOR": "1", "ALMIDE_RUN_PROJECT_DIR": os.path.join(tempfile.gettempdir(), "permtable-run")}
    env.update(extra)
    return env


def sh(cmd, cwd, env=None, timeout=180):
    try:
        r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout, env=clean_env(env or {}))
        return r.returncode, r.stdout, r.stderr
    except subprocess.TimeoutExpired:
        return 124, "", "timed out after %d s" % timeout


def project(manifest, source):
    d = tempfile.mkdtemp(prefix="permtable-")
    os.makedirs(os.path.join(d, "src"))
    open(os.path.join(d, "almide.toml"), "w", encoding="utf-8").write(manifest)
    open(os.path.join(d, "src", "main.almd"), "w", encoding="utf-8").write(source)
    return d


def one_run(almide, manifest, source, r):
    d = project(manifest, source)
    try:
        for name, text in r["files"].items():
            open(os.path.join(d, name), "w", encoding="utf-8").write(text)
        shown = "almide run src/main.almd -- " + " ".join(json.dumps(a) for a in r["args"])
        rc, out, err = sh([almide, "run", "src/main.almd", "--target", "wasm", "--"] + r["args"], d, r["env"])
        if rc != 0:
            return "`%s` exited %d:\n%s%s" % (shown, rc, out, err)
        if r["stdout"] is not None and out != r["stdout"]:
            return "`%s` printed:\n%s\nexpected:\n%s" % (shown, out, r["stdout"])
        if r["stdout_re"] is not None and not re.match(r["stdout_re"], out):
            return "`%s` printed:\n%s\nexpected a match of the pattern:\n%s" % (shown, out, r["stdout_re"])
        if r["stderr_has"] and r["stderr_has"] not in err:
            return "`%s` wrote to standard error:\n%s\nexpected it to hold: %s" % (shown, err, r["stderr_has"])
        if r["stderr_lacks"] and r["stderr_lacks"] in err:
            return "`%s` wrote to standard error:\n%s\nexpected nothing holding: %s" % (shown, err, r["stderr_lacks"])
        for name, text in r["file_is"].items():
            p = os.path.join(d, name)
            got = open(p, encoding="utf-8").read() if os.path.isfile(p) else None
            if got != text:
                return "after `%s` the file %s holds %r, expected %r" % (shown, name, got, text)
        for name in r["absent"]:
            if os.path.exists(os.path.join(d, name)):
                return "after `%s` the file %s exists, expected none" % (shown, name)
        return None
    finally:
        shutil.rmtree(d, ignore_errors=True)


def judge(unit):
    t = tasks.TASKS[unit["task"]]
    almide = BIN[unit["arm"]]
    manifest, source = unit["manifest"], unit["source"]
    fail = lambda stage, text: {"id": unit["id"], "pass": False, "stage": stage, "feedback": text[-LIMIT:]}
    d = project(manifest, source)
    try:
        rc, out, err = sh([almide, "check", "src/main.almd"], d)
        if rc != 0:
            return fail("check", "`almide check src/main.almd` failed:\n" + out + err)
        rc, out, err = sh([almide, "test", "src/main.almd"], d)
        if rc != 0:
            return fail("test", "`almide test src/main.almd` failed:\n" + out + err)
    finally:
        shutil.rmtree(d, ignore_errors=True)
    for r in t["visible_runs"]:
        why = one_run(almide, manifest, source, r)
        if why:
            return fail("run", why)
    d = project(manifest, source + "\n" + t["hidden"])
    try:
        rc, out, err = sh([almide, "test", "src/main.almd"], d)
        if rc != 0:
            return {"id": unit["id"], "pass": False, "stage": "hidden-test", "feedback": None, "detail": (out + err)[-LIMIT:]}
    finally:
        shutil.rmtree(d, ignore_errors=True)
    for r in t["hidden_runs"]:
        why = one_run(almide, manifest, source, r)
        if why:
            return {"id": unit["id"], "pass": False, "stage": "hidden-run", "feedback": None, "detail": why[-LIMIT:]}
    return {"id": unit["id"], "pass": True, "stage": "", "feedback": None}


def main():
    units = json.load(open(sys.argv[1], encoding="utf-8"))
    with concurrent.futures.ThreadPoolExecutor(max_workers=int(os.environ.get("JUDGES", "8"))) as pool:
        out = list(pool.map(judge, units))
    json.dump(out, open(sys.argv[2], "w", encoding="utf-8"), indent=1)
    print("judged %d: %d pass" % (len(out), sum(1 for o in out if o["pass"])))


if __name__ == "__main__":
    main()
