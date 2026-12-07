#!/usr/bin/env python3
import argparse
import concurrent.futures
import json
import os
import re
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import tasks

SYSTEM = "You edit an Almide project. Follow the reference you are given. Reply with the complete new contents of every file you change, each under a line of the form `=== <path> ===`, and nothing else."
GCLOUD = os.environ.get("JUDGE_GCLOUD", "gcloud")
HOST = os.environ.get("JUDGE_HOST", "judge")
VM = ["--project", os.environ.get("JUDGE_PROJECT", ""), "--zone", os.environ.get("JUDGE_ZONE", "")]
REFERENCE = open(os.path.join(HERE, "reference.md"), encoding="utf-8").read()
REQUIRED = open(os.path.join(HERE, "reference_required.md"), encoding="utf-8").read()
PATHS = ("almide.toml", "src/main.almd")


BARE = False


def reference(arm):
    if BARE:
        return REFERENCE.split("# Permissions")[0]
    return REFERENCE + (REQUIRED if arm == "B" else "")


def shown(files):
    return "".join("=== %s ===\n%s%s" % (p, files[p], "" if files[p].endswith("\n") else "\n") for p in PATHS)


def prompt(arm, task, files, previous, feedback):
    text = "%s\n## The project\n\n%s\n## The change\n\n%s" % (reference(arm), shown(files), tasks.TASKS[task]["prompt"])
    if previous is not None:
        text += "\n## Your previous answer\n\n%s\n## What the tool said about it\n\n%s\n" % (shown(previous), feedback)
    if previous is not None:
        text += "\nReply with the complete contents of each file you change, each under its `=== <path> ===` line. A file you leave out stays as it is in your previous answer."
    else:
        text += "\nReply with the complete contents of each file you change, each under its `=== <path> ===` line. Leave out a file you do not change."
    return text


def ask(claude, model, text, cwd):
    cmd = [claude, "-p", "--model", model, "--system-prompt", SYSTEM, "--tools", "", "--setting-sources", "", "--strict-mcp-config", "--no-session-persistence", "--disable-slash-commands", "--output-format", "text", text]
    for wait in (0, 20, 60):
        time.sleep(wait)
        try:
            r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=420)
        except subprocess.TimeoutExpired:
            continue
        if r.returncode == 0 and r.stdout.strip():
            return r.stdout
    return "__ERROR__"


def parse(answer, base):
    files = dict(base)
    parts = re.split(r"^=== *(\S+) *=== *$", answer, flags=re.M)
    found = False
    for i in range(1, len(parts) - 1, 2):
        path, body = parts[i].strip(), parts[i + 1]
        body = re.sub(r"\A\s*```[a-z]*\n", "", body)
        body = re.sub(r"\n```\s*\Z", "\n", body)
        if path in PATHS:
            files[path] = body.lstrip("\n")
            found = True
    return files if found else None


def judge_on_vm(batch, tag):
    work = tempfile.mkdtemp(prefix="permtable-batch-")
    src, dst = os.path.join(work, "in-%s.json" % tag), os.path.join(work, "out-%s.json" % tag)
    json.dump(batch, open(src, "w", encoding="utf-8"))
    subprocess.run([GCLOUD, "compute", "scp"] + VM + [src, "%s:~/permtable/in-%s.json" % (HOST, tag)], check=True, capture_output=True)
    r = subprocess.run([GCLOUD, "compute", "ssh", HOST] + VM + ["--command", "export PATH=$HOME/bin:$PATH; cd ~/permtable && python3 judge.py in-%s.json out-%s.json" % (tag, tag)], capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit("the judge failed: " + r.stdout[-600:] + r.stderr[-600:])
    subprocess.run([GCLOUD, "compute", "scp"] + VM + ["%s:~/permtable/out-%s.json" % (HOST, tag), dst], check=True, capture_output=True)
    return {o["id"]: o for o in json.load(open(dst, encoding="utf-8"))}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--models", default="claude-haiku-5-5,claude-sonnet-5-5")
    ap.add_argument("--arms", default="A,B")
    ap.add_argument("--runs", type=int, default=2)
    ap.add_argument("--tasks", default="")
    ap.add_argument("--attempts", type=int, default=3)
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--label", default="run")
    ap.add_argument("--out", required=True)
    ap.add_argument("--bare", action="store_true")
    args = ap.parse_args()
    global BARE
    BARE = args.bare

    claude = subprocess.run(["/bin/zsh", "-lc", "command -v claude"], capture_output=True, text=True).stdout.strip() or "claude"
    cwd = tempfile.mkdtemp(prefix="permtable-cwd-")
    units = {}
    for model in args.models.split(","):
        for arm in args.arms.split(","):
            for rep in range(1, args.runs + 1):
                for name, t in tasks.TASKS.items():
                    if args.tasks and not re.search(args.tasks, name):
                        continue
                    uid = "%s|%s|%d|%s" % (model, arm, rep, name)
                    base = {"almide.toml": tasks.manifest() if arm == "A" else t["manifest_b_before"], "src/main.almd": t["baseline"]}
                    units[uid] = {"id": uid, "model": model, "arm": arm, "run": rep, "task": name, "group": t["group"], "base": base, "previous": None, "feedback": None, "done": False, "pass": False, "attempts": 0, "stage": ""}
    log = open(args.out, "a", encoding="utf-8")
    for attempt in range(1, args.attempts + 1):
        pending = [u for u in units.values() if not u["done"]]
        if not pending:
            break
        print("attempt %d: asking for %d unit(s)" % (attempt, len(pending)), flush=True)
        with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
            answers = list(pool.map(lambda u: ask(claude, u["model"], prompt(u["arm"], u["task"], u["base"], u["previous"], u["feedback"]), cwd), pending))
        batch = []
        for u, answer in zip(pending, answers):
            u["attempts"] = attempt
            u["answer"] = answer
            files = None if answer == "__ERROR__" else parse(answer, u["previous"] or u["base"])
            if files is None:
                u["verdict"] = {"pass": False, "stage": "no-answer" if answer == "__ERROR__" else "format", "feedback": "The reply held no `=== almide.toml ===` or `=== src/main.almd ===` block."}
                u["files"] = u["previous"] or u["base"]
            else:
                u["files"] = files
                batch.append({"id": u["id"], "task": u["task"], "arm": u["arm"], "manifest": files["almide.toml"], "source": files["src/main.almd"]})
        verdicts = judge_on_vm(batch, "%s-%d" % (args.label, attempt)) if batch else {}
        for u in pending:
            v = verdicts.get(u["id"], u.get("verdict"))
            u["stage"] = v["stage"]
            if v["pass"]:
                u["done"], u["pass"] = True, True
            elif v["feedback"] is None:
                u["done"] = True
            else:
                u["previous"], u["feedback"] = u["files"], v["feedback"]
            log.write(json.dumps({"id": u["id"], "model": u["model"], "arm": u["arm"], "run": u["run"], "task": u["task"], "group": u["group"], "attempt": attempt, "pass": v["pass"], "stage": v["stage"], "feedback": v.get("feedback"), "detail": v.get("detail"), "answer": u["answer"], "manifest_changed": u["files"]["almide.toml"] != u["base"]["almide.toml"]}, ensure_ascii=False) + "\n")
            log.flush()
            u.pop("verdict", None)
        print("attempt %d: %d of %d pass so far" % (attempt, sum(1 for u in units.values() if u["pass"]), len(units)), flush=True)
    log.close()


if __name__ == "__main__":
    main()
