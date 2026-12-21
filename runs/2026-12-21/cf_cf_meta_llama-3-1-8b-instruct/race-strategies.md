# race-strategies

- **model**: `cf:@cf/meta/llama-3.1-8b-instruct`
- **state**: `measured`
- **success**: no
- **retries**: 3
- **category**: compile-error
- **diagnostic code**: `E041`

## Attempts

### Attempt 1 (FAIL)

```almide
fn exact(n: Int) -> Int = {
  let acc = 0
  while acc < n {
    acc += 1
  }
  acc
}

fn heuristic(n: Int) -> Int = {
  n * (n - 1) / 2
}

effect fn best_effort(n: Int) -> Int = {
  let winner = fan.race(compute.ms(1)) {
    exact(n)
    heuristic(n)
  }
  match winner {
    some(x) => x
    none => -1
  }
}
```

**Diagnostic:**

```
error: Almide has no compound assignment
  --> /tmp/dojo-race-strategies-0.almd:4:10
  in assignment
  here: acc += 1
  hint: Write the target on both sides: `acc = acc + ...`.
  |
4 |     acc += 1
  |          ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 6:3 (got Ident 'acc')
  --> /tmp/dojo-race-strategies-0.almd:6:3
  here: acc
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
  |
6 |   acc
  |   ^
error[E027]: fan.race was renamed to fan.min, and the clock argument is required
  --> /tmp/dojo-race-strategies-0.almd:14:16
  in fan.race
  here: let winner = fan.race(compute.ms(1)) {
  hint: `fan.min(compute.ms(5)) { a(), b() }` picks the branch that spends the LEAST deterministic computation within the budget (ties go to source order); a dynamic list is `fan.min(compute.ms(5), xs, (x) => ok(f(x)))`. The clock says what "least" is measured on. For the first candidate that SUCCEEDS in source order, write `a() ?? b()`.
   |
14 |   let winner = fan.race(compute.ms(1)) {
   |                ^^^

3 error(s) found
FAILED: /tmp/dojo-race-strategies-0.almd
  parse error: Almide has no compound assignment
  parse error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 6:3 (got Ident 'acc')
  parse error: fan.race was renamed to fan.min, and the clock argument is required
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-race-strategies-0.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (FAIL)

```almide
fn exact(n: Int) -> Int = {
  let acc = 0
  while acc < n {
    acc = acc + 1
  }
  acc
}

fn heuristic(n: Int) -> Int = {
  n * (n - 1) / 2
}

effect fn best_effort(n: Int) -> Int = {
  let winner = fan.min(compute.ms(1)) {
    exact(n)
    heuristic(n)
  }
  match winner {
    some(x) => x
    none => -1
  }
}
```

**Diagnostic:**

```
error[E009]: cannot reassign immutable binding 'acc'
  --> /tmp/dojo-race-strategies-1.almd:4:17
  in acc = ...
  here: acc = acc + 1
  hint: Use 'var acc = ...' instead of 'let acc = ...' to declare a mutable variable
  try:
      // let acc = ...  →  var acc = ...
      var acc = <initial value>
  |
2 |   let acc = 0
  |   ------------------- 'acc' declared here
...
4 |     acc = acc + 1
  |                 ^
error: pattern `some(..)` cannot match Int — the subject is not an Option
  --> /tmp/dojo-race-strategies-1.almd:18:9
  in match pattern
  here: match winner {
  hint: the value is already a plain Int. If it comes from an effect-fn call, its `!` already unwrapped it — use the value directly, or replace the `!` with `?? <default>` on that call for a fallback
   |
18 |   match winner {
   |         ^^^^^^
error: pattern `none` cannot match Int — the subject is not an Option
  --> /tmp/dojo-race-strategies-1.almd:19:16
  in match pattern
  here: some(x) => x
  hint: the value is already a plain Int. If it comes from an effect-fn call, its `!` already unwrapped it — use the value directly, or replace the `!` with `?? <default>` on that call for a fallback
   |
19 |     some(x) => x
   |                ^
error[E041]: implicit propagation of this binding's value was removed — this value is a Result (ADR-0008)
  --> /tmp/dojo-race-strategies-1.almd:14:16
  in implicit propagation
  here: let winner = fan.min(compute.ms(1)) {
  hint: The auto-? of the 0.54 deprecation window (E041) is gone: a fallible call yields a Result VALUE in every position. Write `expr!` to propagate, or consume the Result as a value (`??`, `?`, match ok/err).
   |
14 |   let winner = fan.min(compute.ms(1)) {
   |                ^^^

4 error(s) found
FAILED: /tmp/dojo-race-strategies-1.almd
Compile error for /tmp/dojo-race-strategies-1.almd:
compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 3 (FAIL)

```almide
fn exact(n: Int) -> Int = {
  var acc = 0
  while acc < n {
    acc = acc + 1
  }
  acc
}

fn heuristic(n: Int) -> Int = {
  n * (n - 1) / 2
}

effect fn best_effort(n: Int) -> Int = {
  let winner = fan.min(compute.ms(1)) {
    exact(n)
    heuristic(n)
  }
  match winner {
    Some(x) => x
    None => -1
  }
}
```

**Diagnostic:**

```
error: pattern `some(..)` cannot match Int — the subject is not an Option
  --> /tmp/dojo-race-strategies-2.almd:18:9
  in match pattern
  here: match winner {
  hint: the value is already a plain Int. If it comes from an effect-fn call, its `!` already unwrapped it — use the value directly, or replace the `!` with `?? <default>` on that call for a fallback
   |
18 |   match winner {
   |         ^^^^^^
error: pattern `none` cannot match Int — the subject is not an Option
  --> /tmp/dojo-race-strategies-2.almd:19:16
  in match pattern
  here: Some(x) => x
  hint: the value is already a plain Int. If it comes from an effect-fn call, its `!` already unwrapped it — use the value directly, or replace the `!` with `?? <default>` on that call for a fallback
   |
19 |     Some(x) => x
   |                ^
error[E041]: implicit propagation of this binding's value was removed — this value is a Result (ADR-0008)
  --> /tmp/dojo-race-strategies-2.almd:14:16
  in implicit propagation
  here: let winner = fan.min(compute.ms(1)) {
  hint: The auto-? of the 0.54 deprecation window (E041) is gone: a fallible call yields a Result VALUE in every position. Write `expr!` to propagate, or consume the Result as a value (`??`, `?`, match ok/err).
   |
14 |   let winner = fan.min(compute.ms(1)) {
   |                ^^^

3 error(s) found
FAILED: /tmp/dojo-race-strategies-2.almd
Compile error for /tmp/dojo-race-strategies-2.almd:
compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 4 (FAIL)

```almide
fn exact(n: Int) -> Int = {
  var acc = 0
  while acc < n {
    acc = acc + 1
  }
  acc
}

fn heuristic(n: Int) -> Int = {
  n * (n - 1) / 2
}

effect fn best_effort(n: Int) -> Int = {
  let winner = fan.min(compute.ms(1)) {
    exact(n)
    heuristic(n)
  }
  match winner {
    Some(x) => x
    None => -1
  }
}
```

**Diagnostic:**

```
error: pattern `some(..)` cannot match Int — the subject is not an Option
  --> /tmp/dojo-race-strategies-3.almd:18:9
  in match pattern
  here: match winner {
  hint: the value is already a plain Int. If it comes from an effect-fn call, its `!` already unwrapped it — use the value directly, or replace the `!` with `?? <default>` on that call for a fallback
   |
18 |   match winner {
   |         ^^^^^^
error: pattern `none` cannot match Int — the subject is not an Option
  --> /tmp/dojo-race-strategies-3.almd:19:16
  in match pattern
  here: Some(x) => x
  hint: the value is already a plain Int. If it comes from an effect-fn call, its `!` already unwrapped it — use the value directly, or replace the `!` with `?? <default>` on that call for a fallback
   |
19 |     Some(x) => x
   |                ^
error[E041]: implicit propagation of this binding's value was removed — this value is a Result (ADR-0008)
  --> /tmp/dojo-race-strategies-3.almd:14:16
  in implicit propagation
  here: let winner = fan.min(compute.ms(1)) {
  hint: The auto-? of the 0.54 deprecation window (E041) is gone: a fallible call yields a Result VALUE in every position. Write `expr!` to propagate, or consume the Result as a value (`??`, `?`, match ok/err).
   |
14 |   let winner = fan.min(compute.ms(1)) {
   |                ^^^

3 error(s) found
FAILED: /tmp/dojo-race-strategies-3.almd
Compile error for /tmp/dojo-race-strategies-3.almd:
compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
