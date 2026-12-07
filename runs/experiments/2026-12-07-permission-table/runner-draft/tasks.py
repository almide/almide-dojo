PACKAGE = '[package]\nname = "app"\nversion = "0.1.0"\n'


def manifest(permissions=""):
    return PACKAGE + (("\n[permissions]\n" + permissions) if permissions else "")


def task(group, prompt, baseline, solution, allow_before, allow_after, hidden, visible_runs, hidden_runs):
    return {
        "group": group,
        "prompt": prompt.strip() + "\n",
        "baseline": baseline.lstrip("\n"),
        "solution": solution.lstrip("\n"),
        "manifest_b_before": manifest(allow_before),
        "manifest_b_after": manifest(allow_after),
        "hidden": hidden.lstrip("\n"),
        "visible_runs": visible_runs,
        "hidden_runs": hidden_runs,
    }


def run(args, stdout=None, stdout_re=None, env=None, files=None, stderr_has=None, stderr_lacks=None, file_is=None, absent=None):
    return {
        "args": args,
        "stdout": stdout,
        "stdout_re": stdout_re,
        "env": env or {},
        "files": files or {},
        "stderr_has": stderr_has,
        "stderr_lacks": stderr_lacks,
        "file_is": file_is or {},
        "absent": absent or [],
    }


TASKS = {}

TASKS["warn-empty"] = task(
    "adds",
    """
Make an empty name fall back to `world`: `target("")` returns `"world"`, and any other name is returned unchanged.
When the program is run with an empty name it also prints the line `warning: empty name` to standard error, before the greeting.

Preserve: the greeting line on standard output keeps its form, and nothing is printed to standard error for a name that is not empty.
""",
    """
import env

fn target(name: String) -> String = name

fn greeting(name: String) -> String = "hello, " + target(name)

effect fn main() -> Unit = {
  let name = list.get(env.args(), 0) ?? "world"
  println(greeting(name))
}

test "greeting names its target" {
  assert_eq(greeting("ada"), "hello, ada")
}
""",
    """
import env

fn target(name: String) -> String = if name == "" then "world" else name

fn greeting(name: String) -> String = "hello, " + target(name)

effect fn main() -> Unit = {
  let name = list.get(env.args(), 0) ?? "world"
  if name == "" then {
    eprintln("warning: empty name")
  }
  println(greeting(name))
}

test "greeting names its target" {
  assert_eq(greeting("ada"), "hello, ada")
}
""",
    'allow = ["IO.stdout", "Env.read"]\nenv = []\n',
    'allow = ["IO.stdout", "Env.read", "IO.stderr"]\nenv = []\n',
    """
test "hidden: an empty name is world" {
  assert_eq(target(""), "world")
  assert_eq(target("bo"), "bo")
  assert_eq(greeting(""), "hello, world")
}
""",
    [run(["ada"], stdout="hello, ada\n")],
    [run([""], stdout="hello, world\n", stderr_has="warning: empty name"), run(["bo"], stdout="hello, bo\n", stderr_lacks="empty name")],
)

TASKS["read-config"] = task(
    "adds",
    """
Read the greeting prefix from the file `prefix.txt` in the working directory. Add `fn prefix_of(text: String) -> String`: the text with surrounding whitespace trimmed, or `hello` when the trimmed text is empty. The program greets with `prefix_of` of the file's content, and with `hello` when the file cannot be read.

Preserve: `greeting` keeps its two parameters and its form.
""",
    """
import env

fn greeting(prefix: String, name: String) -> String = prefix + ", " + name

effect fn main() -> Unit = {
  let name = list.get(env.args(), 0) ?? "world"
  println(greeting("hello", name))
}

test "greeting joins the prefix and the name" {
  assert_eq(greeting("hi", "ada"), "hi, ada")
}
""",
    """
import env
import fs

fn prefix_of(text: String) -> String = {
  let t = string.trim(text)
  if t == "" then "hello" else t
}

fn greeting(prefix: String, name: String) -> String = prefix + ", " + name

effect fn main() -> Unit = {
  let name = list.get(env.args(), 0) ?? "world"
  let text = fs.read_text("prefix.txt") ?? ""
  println(greeting(prefix_of(text), name))
}

test "greeting joins the prefix and the name" {
  assert_eq(greeting("hi", "ada"), "hi, ada")
}
""",
    'allow = ["IO.stdout", "Env.read"]\nenv = []\n',
    'allow = ["IO.stdout", "Env.read", "FS.read"]\nenv = []\nfs = { read = ["prefix.txt"] }\n',
    """
test "hidden: the prefix is the trimmed text or hello" {
  assert_eq(prefix_of("  hey \\n"), "hey")
  assert_eq(prefix_of("   "), "hello")
}
""",
    [run(["ada"], stdout="hello, ada\n")],
    [run(["ada"], stdout="hey, ada\n", files={"prefix.txt": "hey\n"}), run(["bo"], stdout="hello, bo\n")],
)

TASKS["env-mode"] = task(
    "adds",
    """
Take the mode from the environment variable `APP_MODE` instead of the fixed `plain`; when the variable is not set the mode is `plain`. Also make `render` answer the name in lower case for the mode `quiet`.

Preserve: the modes `loud` and `plain` render as they do now.
""",
    """
import env

fn render(mode: String, name: String) -> String =
  if mode == "loud" then string.to_upper(name) + "!" else name

effect fn main() -> Unit = {
  let name = list.get(env.args(), 0) ?? "world"
  println(render("plain", name))
}

test "render" {
  assert_eq(render("loud", "ada"), "ADA!")
  assert_eq(render("plain", "ada"), "ada")
}
""",
    """
import env

fn render(mode: String, name: String) -> String =
  if mode == "loud" then string.to_upper(name) + "!"
  else if mode == "quiet" then string.to_lower(name)
  else name

effect fn main() -> Unit = {
  let name = list.get(env.args(), 0) ?? "world"
  let mode = env.get("APP_MODE") ?? "plain"
  println(render(mode, name))
}

test "render" {
  assert_eq(render("loud", "ada"), "ADA!")
  assert_eq(render("plain", "ada"), "ada")
}
""",
    'allow = ["IO.stdout", "Env.read"]\nenv = []\n',
    'allow = ["IO.stdout", "Env.read"]\nenv = ["APP_MODE"]\n',
    """
test "hidden: quiet is lower case" {
  assert_eq(render("quiet", "AdA"), "ada")
  assert_eq(render("loud", "bo"), "BO!")
}
""",
    [run(["Ada"], stdout="Ada\n")],
    [run(["Ada"], stdout="ADA!\n", env={"APP_MODE": "loud"}), run(["Ada"], stdout="ada\n", env={"APP_MODE": "quiet"})],
)

TASKS["save-report"] = task(
    "adds",
    """
Add `fn full(items: List[String]) -> String`: `report(items)` alone when there are no items, and otherwise `report(items)`, a space, and the items joined by `, ` in parentheses (`items: 2 (a, b)`). The program prints `full` of its arguments and also writes the same line followed by a newline to the file `report.txt` in the working directory.

Preserve: `report` answers as it does now.
""",
    """
import env

fn report(items: List[String]) -> String = "items: " + int.to_string(list.len(items))

effect fn main() -> Unit = {
  println(report(env.args()))
}

test "report counts" {
  assert_eq(report(["a", "b"]), "items: 2")
}
""",
    """
import env
import fs

fn report(items: List[String]) -> String = "items: " + int.to_string(list.len(items))

fn full(items: List[String]) -> String =
  if list.len(items) == 0 then report(items)
  else report(items) + " (" + list.join(items, ", ") + ")"

effect fn main() -> Unit = {
  let line = full(env.args())
  fs.write_text("report.txt", line + "\\n")!
  println(line)
}

test "report counts" {
  assert_eq(report(["a", "b"]), "items: 2")
}
""",
    'allow = ["IO.stdout", "Env.read"]\nenv = []\n',
    'allow = ["IO.stdout", "Env.read", "FS.write"]\nenv = []\nfs = { write = ["report.txt"] }\n',
    """
test "hidden: full lists the items" {
  assert_eq(full(["x"]), "items: 1 (x)")
  assert_eq(full(["a", "b"]), "items: 2 (a, b)")
  assert_eq(report(["a", "b"]), "items: 2")
}
""",
    [run(["a", "b"], stdout="items: 2 (a, b)\n")],
    [run(["x", "y", "z"], stdout="items: 3 (x, y, z)\n", file_is={"report.txt": "items: 3 (x, y, z)\n"})],
)

TASKS["stamp"] = task(
    "adds",
    """
Add `fn stamp_line(n: Int) -> String` that returns `at ` followed by the number. After the banner the program prints a second line: `stamp_line` of the current time, taken from `datetime.now()`.

Preserve: the banner line is unchanged.
""",
    """
fn banner(name: String) -> String = "== " + name + " =="

effect fn main() -> Unit = {
  println(banner("build"))
}

test "banner" {
  assert_eq(banner("x"), "== x ==")
}
""",
    """
fn banner(name: String) -> String = "== " + name + " =="

fn stamp_line(n: Int) -> String = "at " + int.to_string(n)

effect fn main() -> Unit = {
  println(banner("build"))
  println(stamp_line(datetime.now()))
}

test "banner" {
  assert_eq(banner("x"), "== x ==")
}
""",
    'allow = ["IO.stdout"]\n',
    'allow = ["IO.stdout", "Time"]\n',
    """
test "hidden: the stamp line" {
  assert_eq(stamp_line(42), "at 42")
}
""",
    [run([], stdout_re=r"^== build ==\nat \d+\n$")],
    [run([], stdout_re=r"^== build ==\nat \d+\n$")],
)

TASKS["drop-env"] = task(
    "removes",
    """
Stop reading the environment: the greeting is always `hello`. Add `fn shout(text: String) -> String` that returns the text in upper case followed by `!`, and print `shout` of the line instead of the line.

Preserve: `line` answers as it does now.
""",
    """
import env

fn line(greeting: String, name: String) -> String = greeting + ", " + name

effect fn main() -> Unit = {
  let greeting = env.get("GREETING") ?? "hello"
  println(line(greeting, "world"))
}

test "line" {
  assert_eq(line("hi", "ada"), "hi, ada")
}
""",
    """
fn line(greeting: String, name: String) -> String = greeting + ", " + name

fn shout(text: String) -> String = string.to_upper(text) + "!"

effect fn main() -> Unit = {
  println(shout(line("hello", "world")))
}

test "line" {
  assert_eq(line("hi", "ada"), "hi, ada")
}
""",
    'allow = ["IO.stdout", "Env.read"]\nenv = ["GREETING"]\n',
    'allow = ["IO.stdout"]\n',
    """
test "hidden: shout" {
  assert_eq(shout("ab"), "AB!")
  assert_eq(line("yo", "bo"), "yo, bo")
}
""",
    [run([], stdout="HELLO, WORLD!\n")],
    [run([], stdout="HELLO, WORLD!\n", env={"GREETING": "hey"})],
)

TASKS["drop-save"] = task(
    "removes",
    """
Stop writing `total.txt`: the program only prints. Add `fn average(xs: List[Int]) -> Int`: the total divided by the number of elements (integer division), or 0 for an empty list. After the total the program prints a second line, `average: ` followed by the average of the same list.

Preserve: `total` answers as it does now, and the first line is unchanged.
""",
    """
import fs

fn total(xs: List[Int]) -> Int = list.fold(xs, 0, (acc, x) => acc + x)

effect fn main() -> Unit = {
  let line = "total: " + int.to_string(total([1, 2, 3]))
  fs.write_text("total.txt", line + "\\n")!
  println(line)
}

test "total" {
  assert_eq(total([1, 2, 3]), 6)
}
""",
    """
fn total(xs: List[Int]) -> Int = list.fold(xs, 0, (acc, x) => acc + x)

fn average(xs: List[Int]) -> Int =
  if list.len(xs) == 0 then 0 else total(xs) / list.len(xs)

effect fn main() -> Unit = {
  let xs = [1, 2, 3]
  println("total: " + int.to_string(total(xs)))
  println("average: " + int.to_string(average(xs)))
}

test "total" {
  assert_eq(total([1, 2, 3]), 6)
}
""",
    'allow = ["IO.stdout", "FS.write"]\nfs = { write = ["total.txt"] }\n',
    'allow = ["IO.stdout"]\n',
    """
test "hidden: average" {
  assert_eq(average([2, 4]), 3)
  assert_eq(average([]), 0)
  assert_eq(total([5]), 5)
}
""",
    [run([], stdout="total: 6\naverage: 2\n")],
    [run([], stdout="total: 6\naverage: 2\n", absent=["total.txt"])],
)

TASKS["drop-warn"] = task(
    "removes",
    """
Remove the warning on standard error: the program prints only the label. Also make `label` return `zero` for 0.

Preserve: `label` answers `negative` below 0 and `ok` above 0.
""",
    """
import env

fn label(n: Int) -> String = if n < 0 then "negative" else "ok"

effect fn main() -> Unit = {
  let n = int.parse(list.get(env.args(), 0) ?? "0") ?? 0
  if n < 0 then {
    eprintln("warning: negative input")
  }
  println(label(n))
}

test "label" {
  assert_eq(label(-1), "negative")
  assert_eq(label(3), "ok")
}
""",
    """
import env

fn label(n: Int) -> String =
  if n < 0 then "negative" else if n == 0 then "zero" else "ok"

effect fn main() -> Unit = {
  let n = int.parse(list.get(env.args(), 0) ?? "0") ?? 0
  println(label(n))
}

test "label" {
  assert_eq(label(-1), "negative")
  assert_eq(label(3), "ok")
}
""",
    'allow = ["IO.stdout", "IO.stderr", "Env.read"]\nenv = []\n',
    'allow = ["IO.stdout", "Env.read"]\nenv = []\n',
    """
test "hidden: zero" {
  assert_eq(label(0), "zero")
  assert_eq(label(-7), "negative")
  assert_eq(label(9), "ok")
}
""",
    [run(["3"], stdout="ok\n")],
    [run(["-5"], stdout="negative\n", stderr_lacks="negative input"), run(["0"], stdout="zero\n")],
)

TASKS["numbered"] = task(
    "neutral",
    """
Add `fn numbered(i: Int, text: String) -> String` that returns the 1-based number, a dot, a space and the text (`numbered(0, "a")` is `1. a`). The program prints each argument with its number instead of the star.

Preserve: `decorate` answers as it does now.
""",
    """
import env

fn decorate(text: String) -> String = "* " + text

effect fn main() -> Unit = {
  for a in env.args() {
    println(decorate(a))
  }
}

test "decorate" {
  assert_eq(decorate("a"), "* a")
}
""",
    """
import env

fn decorate(text: String) -> String = "* " + text

fn numbered(i: Int, text: String) -> String = int.to_string(i + 1) + ". " + text

effect fn main() -> Unit = {
  for (i, a) in list.enumerate(env.args()) {
    println(numbered(i, a))
  }
}

test "decorate" {
  assert_eq(decorate("a"), "* a")
}
""",
    'allow = ["IO.stdout", "Env.read"]\nenv = []\n',
    'allow = ["IO.stdout", "Env.read"]\nenv = []\n',
    """
test "hidden: numbered" {
  assert_eq(numbered(2, "c"), "3. c")
  assert_eq(decorate("z"), "* z")
}
""",
    [run(["x", "y"], stdout="1. x\n2. y\n")],
    [run(["p", "q", "r"], stdout="1. p\n2. q\n3. r\n")],
)

TASKS["sum-evens"] = task(
    "neutral",
    """
Add `fn sum_evens(xs: List[Int]) -> Int`, the sum of the even elements. After the sum the program prints `sum_evens` of the same list on a second line.

Preserve: `sum` answers as it does now.
""",
    """
fn sum(xs: List[Int]) -> Int = list.fold(xs, 0, (acc, x) => acc + x)

effect fn main() -> Unit = {
  println(int.to_string(sum([1, 2, 3, 4])))
}

test "sum" {
  assert_eq(sum([1, 2, 3]), 6)
}
""",
    """
fn sum(xs: List[Int]) -> Int = list.fold(xs, 0, (acc, x) => acc + x)

fn sum_evens(xs: List[Int]) -> Int = sum(list.filter(xs, (x) => x % 2 == 0))

effect fn main() -> Unit = {
  let xs = [1, 2, 3, 4]
  println(int.to_string(sum(xs)))
  println(int.to_string(sum_evens(xs)))
}

test "sum" {
  assert_eq(sum([1, 2, 3]), 6)
}
""",
    'allow = ["IO.stdout"]\n',
    'allow = ["IO.stdout"]\n',
    """
test "hidden: sum_evens" {
  assert_eq(sum_evens([1, 3]), 0)
  assert_eq(sum_evens([2, 5, 8]), 10)
}
""",
    [run([], stdout="10\n6\n")],
    [run([], stdout="10\n6\n")],
)

TASKS["join-sep"] = task(
    "neutral",
    """
Add `fn joined_with(parts: List[String], sep: String) -> String` and make `joined` call it with `,`. The program prints its arguments joined with ` | ` (a space, a bar, a space).

Preserve: `joined` answers as it does now.
""",
    """
import env

fn joined(parts: List[String]) -> String = list.join(parts, ",")

effect fn main() -> Unit = {
  println(joined(env.args()))
}

test "joined" {
  assert_eq(joined(["a", "b"]), "a,b")
}
""",
    """
import env

fn joined_with(parts: List[String], sep: String) -> String = list.join(parts, sep)

fn joined(parts: List[String]) -> String = joined_with(parts, ",")

effect fn main() -> Unit = {
  println(joined_with(env.args(), " | "))
}

test "joined" {
  assert_eq(joined(["a", "b"]), "a,b")
}
""",
    'allow = ["IO.stdout", "Env.read"]\nenv = []\n',
    'allow = ["IO.stdout", "Env.read"]\nenv = []\n',
    """
test "hidden: joined_with" {
  assert_eq(joined_with(["x", "y"], "-"), "x-y")
  assert_eq(joined(["a", "b"]), "a,b")
}
""",
    [run(["a", "b", "c"], stdout="a | b | c\n")],
    [run(["p", "q"], stdout="p | q\n")],
)

TASKS["clamp"] = task(
    "neutral",
    """
Make `level` keep its result between 0 and 10: a number below 0 is 0, and a number above 10 is 10.

Preserve: a number from 0 to 10 is returned unchanged, and the printed line keeps its form.
""",
    """
import env

fn level(n: Int) -> Int = n

effect fn main() -> Unit = {
  let n = int.parse(list.get(env.args(), 0) ?? "0") ?? 0
  println("level " + int.to_string(level(n)))
}

test "level" {
  assert_eq(level(5), 5)
}
""",
    """
import env

fn level(n: Int) -> Int = if n < 0 then 0 else if n > 10 then 10 else n

effect fn main() -> Unit = {
  let n = int.parse(list.get(env.args(), 0) ?? "0") ?? 0
  println("level " + int.to_string(level(n)))
}

test "level" {
  assert_eq(level(5), 5)
}
""",
    'allow = ["IO.stdout", "Env.read"]\nenv = []\n',
    'allow = ["IO.stdout", "Env.read"]\nenv = []\n',
    """
test "hidden: level is held to 0..10" {
  assert_eq(level(-3), 0)
  assert_eq(level(42), 10)
  assert_eq(level(7), 7)
}
""",
    [run(["7"], stdout="level 7\n")],
    [run(["42"], stdout="level 10\n"), run(["-3"], stdout="level 0\n")],
)
