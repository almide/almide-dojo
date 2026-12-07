# Almide in brief

- A file is a list of declarations: `import`, `fn`, `effect fn`, `let`, `test`.
- `fn name(a: Int, b: String) -> String = expr` is a pure function. The body is one expression. A block `{ ... }` is an expression whose value is its last expression.
- `effect fn` may call what reaches outside the program: the standard streams, files, the environment, the clock. A call that can fail is written `f(x)!` (pass the error on) or `f(x) ?? fallback`.
- `let x = expr` binds a name.
- `if c then a else b`. With no `else` it is a statement: `if c then { ... }`.
- `match v { pattern => expr, _ => expr }`.
- `for x in xs { ... }`, `for (i, x) in list.enumerate(xs) { ... }`.
- A lambda: `(x) => x + 1`, `(acc, x) => acc + x`.
- Strings: `"a" + "b"`, `"${x}"`, `"\n"`.
- Lists: `[1, 2, 3]`, `list.len(xs)`, `list.get(xs, i) ?? fallback`, `list.map(xs, f)`, `list.filter(xs, f)`, `list.fold(xs, init, (acc, x) => ...)`, `list.join(strings, sep)`, `list.enumerate(xs)`.
- `string.trim(s)`, `string.to_upper(s)`, `string.to_lower(s)`, `string.len(s)`, `int.to_string(n)`, `int.parse(s) ?? fallback`.
- `string`, `int`, `list` and `datetime` need no import. `import env` and `import fs` are written at the top of the file.
- `println(s)` writes a line to standard output, `eprintln(s)` to standard error.
- `env.args()` is the program's arguments. `env.get(name) ?? fallback` reads an environment variable.
- `fs.read_text(path) ?? fallback` reads a file. `fs.write_text(path, text)!` writes one.
- `datetime.now()` is the current time, an Int.
- `test "name" { assert_eq(a, b) }` is a test, run by `almide test`.

# Permissions (`almide.toml`)

A build refused with `error: capability violation: …` ends with the lines that grant exactly what was reached. The shape:

```toml
[permissions]
allow = ["IO.stdout", "FS.read", "Net.fetch", "Env.read"]  # kinds
fs    = { read = ["./data"] }      # a kind that has a place lists it: fs / net / env / proc / kv
net   = ["api.example.com:443"]    # "*" is every place, [] none; a missing list is refused
env   = ["HOME"]

[permissions.test]                 # what only the tests reach (same keys)
allow = ["FS.write"]
fs    = { write = ["./tmp"] }
```

The kinds: `IO.stdout` (`println`), `IO.stderr` (`eprintln`), `IO.stdin`, `Env.read` (`env.args`, `env.get`; its place list `env` holds variable names, and `env = []` when only the arguments are read), `Env.write`, `FS.read` and `FS.write` (their place list is `fs = { read = [...], write = [...] }`), `Net.fetch`, `Net.listen`, `Proc`, `Time` (`datetime.now`), `Rand`, `Fan`, `Abort`, `KV`.
