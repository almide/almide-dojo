# bounded-total

- **model**: `cf:@cf/meta/llama-3.1-8b-instruct`
- **state**: `measured`
- **success**: no
- **retries**: 3
- **category**: parse-error

## Attempts

### Attempt 1 (FAIL)

```almide
effect fn safe_total(xs: List[Int]) -> Int =
  fan.bounded(compute.ms(100)) { sum(xs) } ?? -1

fn sum(xs: List[Int]) -> Int =
  match xs {
    | [] => 0
    | x :: xs => x + sum(xs)
  }
```

**Diagnostic:**

```
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-bounded-total-0.almd:6:5
  in match
  here: | [] => 0
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
  |
6 |     | [] => 0
  |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-bounded-total-0.almd:7:5
  in match
  here: | x :: xs => x + sum(xs)
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
  |
7 |     | x :: xs => x + sum(xs)
  |     ^
error: Expected FatArrow at line 7:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-0.almd:7:9
  here: | x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
  |
7 |     | x :: xs => x + sum(xs)
  |         ^

3 error(s) found
FAILED: /tmp/dojo-bounded-total-0.almd
  parse error: a match arm does not start with '|': it is 'pattern => expr'
  parse error: a match arm does not start with '|': it is 'pattern => expr'
  parse error: Expected FatArrow at line 7:9 (got Colon ':')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-bounded-total-0.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (FAIL)

```almide
effect fn safe_total(xs: List[Int]) -> Int =
  fan.bounded(compute.ms(100)) { sum(xs) } ?? -1

fn sum(xs: List[Int]) -> Int =
  match xs {
    none => 0
    some(x :: xs) => x + sum(list.drop(xs, 1))
  }
```

**Diagnostic:**

```
error: Expected RParen at line 7:12 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:7:12
  here: some(x :: xs) => x + sum(list.drop(xs, 1))
  hint: Missing ')'. Check for an unclosed '(' earlier in this expression
  |
7 |     some(x :: xs) => x + sum(list.drop(xs, 1))
  |            ^

1 error(s) found
FAILED: /tmp/dojo-bounded-total-1.almd
  parse error: Expected RParen at line 7:12 (got Colon ':')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-bounded-total-1.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 3 (FAIL)

```almide
effect fn safe_total(xs: List[Int]) -> Int =
  fan.bounded(compute.ms(100)) { sum(xs) } ?? -1

fn sum(xs: List[Int]) -> Int =
  match xs {
    none => 0
    some(x :: xs) => x + sum(list.drop(xs, 1))
  }
```

**Diagnostic:**

```
error: Expected RParen at line 7:12 (got Colon ':')
  --> /tmp/dojo-bounded-total-2.almd:7:12
  here: some(x :: xs) => x + sum(list.drop(xs, 1))
  hint: Missing ')'. Check for an unclosed '(' earlier in this expression
  |
7 |     some(x :: xs) => x + sum(list.drop(xs, 1))
  |            ^

1 error(s) found
FAILED: /tmp/dojo-bounded-total-2.almd
  parse error: Expected RParen at line 7:12 (got Colon ':')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-bounded-total-2.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 4 (FAIL)

```almide
effect fn safe_total(xs: List[Int]) -> Int =
  fan.bounded(compute.ms(100)) { sum(xs) } ?? -1

fn sum(xs: List[Int]) -> Int =
  match xs {
    none => 0
    some(x :: xs) => x + sum(list.drop(xs, 1))
  }
```

**Diagnostic:**

```
error: Expected RParen at line 7:12 (got Colon ':')
  --> /tmp/dojo-bounded-total-3.almd:7:12
  here: some(x :: xs) => x + sum(list.drop(xs, 1))
  hint: Missing ')'. Check for an unclosed '(' earlier in this expression
  |
7 |     some(x :: xs) => x + sum(list.drop(xs, 1))
  |            ^

1 error(s) found
FAILED: /tmp/dojo-bounded-total-3.almd
  parse error: Expected RParen at line 7:12 (got Colon ':')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-bounded-total-3.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
