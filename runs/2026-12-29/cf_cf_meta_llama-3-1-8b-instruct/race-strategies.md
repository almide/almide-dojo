# race-strategies

- **model**: `cf:@cf/meta/llama-3.1-8b-instruct`
- **state**: `measured`
- **success**: no
- **retries**: 3
- **category**: parse-error

## Attempts

### Attempt 1 (FAIL)

```almide
fn exact(n: Int) -> Int = {
  let sum = 0
  while n > 0 {
    sum += n
    n -= 1
  }
  sum
}

fn heuristic(n: Int) -> Int = n * (n - 1) / 2

effect fn best_effort(n: Int) -> Int = {
  let (exact_time, heuristic_time) = fan.race(compute.ms(1)) {
    exact(n);
    heuristic(n)
  }
  match (exact_time, heuristic_time) {
    (Some(exact_time), Some(heuristic_time)) => {
      if exact_time < heuristic_time {
        exact(n)
      } else if exact_time > heuristic_time {
        heuristic(n)
      } else {
        exact(n)
      }
    }
    _ => -1
  }
}
```

**Diagnostic:**

```
error: Almide has no compound assignment
  --> /tmp/dojo-race-strategies-0.almd:4:10
  in assignment
  here: sum += n
  hint: Write the target on both sides: `sum = sum + ...`.
  |
4 |     sum += n
  |          ^
error: Almide has no compound assignment
  --> /tmp/dojo-race-strategies-0.almd:5:8
  in assignment
  here: n -= 1
  hint: Write the target on both sides: `n = n - ...`.
  |
5 |     n -= 1
  |        ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 7:3 (got Ident 'sum')
  --> /tmp/dojo-race-strategies-0.almd:7:3
  here: sum
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
  |
7 |   sum
  |   ^
error[E027]: fan.race was renamed to fan.min, and the clock argument is required
  --> /tmp/dojo-race-strategies-0.almd:13:38
  in fan.race
  here: let (exact_time, heuristic_time) = fan.race(compute.ms(1)) {
  hint: `fan.min(compute.ms(5)) { a(), b() }` picks the branch that spends the LEAST deterministic computation within the budget (ties go to source order); a dynamic list is `fan.min(compute.ms(5), xs, (x) => ok(f(x)))`. The clock says what "least" is measured on. For the first candidate that SUCCEEDS in source order, write `a() ?? b()`.
   |
13 |   let (exact_time, heuristic_time) = fan.race(compute.ms(1)) {
   |                                      ^^^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 17:3 (got Match 'match')
  --> /tmp/dojo-race-strategies-0.almd:17:3
  here: match (exact_time, heuristic_time) {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
17 |   match (exact_time, heuristic_time) {
   |   ^

5 error(s) found
FAILED: /tmp/dojo-race-strategies-0.almd
  parse error: Almide has no compound assignment
  parse error: Almide has no compound assignment
  parse error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 7:3 (got Ident 'sum')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-race-strategies-0.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (FAIL)

```almide
fn exact(n: Int) -> Int = {
  let sum = 0
  let i = 0
  while i < n {
    sum = sum + i
    i = i + 1
  }
  sum
}

fn heuristic(n: Int) -> Int = n * (n - 1) / 2

effect fn best_effort(n: Int) -> Int = {
  let (exact_time, heuristic_time) = fan.min(compute.ms(1)) {
    exact(n);
    heuristic(n)
  }
  match (exact_time, heuristic_time) {
    (Some(exact_time), Some(heuristic_time)) => {
      if exact_time < heuristic_time {
        exact(n)
      } else if exact_time > heuristic_time {
        heuristic(n)
      } else {
        exact(n)
      }
    }
    _ => -1
  }
}
```

**Diagnostic:**

```
error: fan.min arms are separated by `,` or a newline, not `;`, at line 15:13
  --> /tmp/dojo-race-strategies-1.almd:15:13
  here: exact(n);
  hint: arms run as parallel siblings — `;` is the sequencing separator and stays legal only INSIDE a block arm: { let x = f(); g(x) }
   |
15 |     exact(n);
   |             ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 18:3 (got Match 'match')
  --> /tmp/dojo-race-strategies-1.almd:18:3
  here: match (exact_time, heuristic_time) {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
18 |   match (exact_time, heuristic_time) {
   |   ^
error[E009]: cannot reassign immutable binding 'sum'
  --> /tmp/dojo-race-strategies-1.almd:5:17
  in sum = ...
  here: sum = sum + i
  hint: Use 'var sum = ...' instead of 'let sum = ...' to declare a mutable variable
  try:
      // let sum = ...  →  var sum = ...
      var sum = <initial value>
  |
2 |   let sum = 0
  |   ------------------- 'sum' declared here
...
5 |     sum = sum + i
  |                 ^
error[E009]: cannot reassign immutable binding 'i'
  --> /tmp/dojo-race-strategies-1.almd:6:13
  in i = ...
  here: i = i + 1
  hint: Use 'var i = ...' instead of 'let i = ...' to declare a mutable variable
  try:
      // let i = ...  →  var i = ...
      var i = <initial value>
  |
3 |   let i = 0
  |   ----------------- 'i' declared here
...
6 |     i = i + 1
  |             ^

4 error(s) found
FAILED: /tmp/dojo-race-strategies-1.almd
  parse error: fan.min arms are separated by `,` or a newline, not `;`, at line 15:13
  parse error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 18:3 (got Match 'match')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-race-strategies-1.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 3 (FAIL)

```almide
fn exact(n: Int) -> Int = {
  var sum = 0
  var i = 0
  while i < n {
    sum = sum + i
    i = i + 1
  }
  sum
}

fn heuristic(n: Int) -> Int = n * (n - 1) / 2

effect fn best_effort(n: Int) -> Int = {
  let (exact_time, heuristic_time) = fan.min(compute.ms(1)) {
    exact(n);
    heuristic(n)
  }
  match (exact_time, heuristic_time) {
    (Some(exact_time), Some(heuristic_time)) => {
      if exact_time < heuristic_time {
        exact(n)
      } else if exact_time > heuristic_time {
        heuristic(n)
      } else {
        exact(n)
      }
    }
    _ => -1
  }
}
```

**Diagnostic:**

```
error: fan.min arms are separated by `,` or a newline, not `;`, at line 15:13
  --> /tmp/dojo-race-strategies-2.almd:15:13
  here: exact(n);
  hint: arms run as parallel siblings — `;` is the sequencing separator and stays legal only INSIDE a block arm: { let x = f(); g(x) }
   |
15 |     exact(n);
   |             ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 18:3 (got Match 'match')
  --> /tmp/dojo-race-strategies-2.almd:18:3
  here: match (exact_time, heuristic_time) {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
18 |   match (exact_time, heuristic_time) {
   |   ^

2 error(s) found
FAILED: /tmp/dojo-race-strategies-2.almd
  parse error: fan.min arms are separated by `,` or a newline, not `;`, at line 15:13
  parse error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 18:3 (got Match 'match')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-race-strategies-2.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 4 (FAIL)

```almide
fn exact(n: Int) -> Int = {
  var sum = 0
  var i = 0
  while i < n {
    sum = sum + i
    i = i + 1
  }
  sum
}

fn heuristic(n: Int) -> Int = n * (n - 1) / 2

effect fn best_effort(n: Int) -> Int = {
  let (exact_time, heuristic_time) = fan.race(compute.ms(1)) {
    exact(n);
    heuristic(n)
  }
  match (exact_time, heuristic_time) {
    (Some(exact_time), Some(heuristic_time)) => {
      if exact_time < heuristic_time {
        exact(n)
      } else if exact_time > heuristic_time {
        heuristic(n)
      } else {
        exact(n)
      }
    }
    _ => -1
  }
}
```

**Diagnostic:**

```
error[E027]: fan.race was renamed to fan.min, and the clock argument is required
  --> /tmp/dojo-race-strategies-3.almd:14:38
  in fan.race
  here: let (exact_time, heuristic_time) = fan.race(compute.ms(1)) {
  hint: `fan.min(compute.ms(5)) { a(), b() }` picks the branch that spends the LEAST deterministic computation within the budget (ties go to source order); a dynamic list is `fan.min(compute.ms(5), xs, (x) => ok(f(x)))`. The clock says what "least" is measured on. For the first candidate that SUCCEEDS in source order, write `a() ?? b()`.
   |
14 |   let (exact_time, heuristic_time) = fan.race(compute.ms(1)) {
   |                                      ^^^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 18:3 (got Match 'match')
  --> /tmp/dojo-race-strategies-3.almd:18:3
  here: match (exact_time, heuristic_time) {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
18 |   match (exact_time, heuristic_time) {
   |   ^

2 error(s) found
FAILED: /tmp/dojo-race-strategies-3.almd
  parse error: fan.race was renamed to fan.min, and the clock argument is required
  parse error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 18:3 (got Match 'match')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-race-strategies-3.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
