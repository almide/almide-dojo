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
  let acc = 0
  while n > 0 {
    acc += n
    n -= 1
  }
  acc
}

fn heuristic(n: Int) -> Int = {
  n * (n - 1) / 2
}

effect fn best_effort(n: Int) -> Int = {
  let (exact_cost, exact_result) = fan.race(compute.ms(1)) { exact(n) }
  let (heuristic_cost, heuristic_result) = fan.race(compute.ms(1)) { heuristic(n) }
  if exact_cost <= heuristic_cost {
    exact_result
  } else if heuristic_cost <= exact_cost {
    heuristic_result
  } else {
    -1
  }
}
```

**Diagnostic:**

```
error: Almide has no compound assignment
  --> /tmp/dojo-race-strategies-0.almd:4:10
  in assignment
  here: acc += n
  hint: Write the target on both sides: `acc = acc + ...`.
  |
4 |     acc += n
  |          ^
error: Almide has no compound assignment
  --> /tmp/dojo-race-strategies-0.almd:5:8
  in assignment
  here: n -= 1
  hint: Write the target on both sides: `n = n - ...`.
  |
5 |     n -= 1
  |        ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 7:3 (got Ident 'acc')
  --> /tmp/dojo-race-strategies-0.almd:7:3
  here: acc
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
  |
7 |   acc
  |   ^
error[E027]: fan.race was renamed to fan.min, and the clock argument is required
  --> /tmp/dojo-race-strategies-0.almd:15:36
  in fan.race
  here: let (exact_cost, exact_result) = fan.race(compute.ms(1)) { exact(n) }
  hint: `fan.min(compute.ms(5)) { a(), b() }` picks the branch that spends the LEAST deterministic computation within the budget (ties go to source order); a dynamic list is `fan.min(compute.ms(5), xs, (x) => ok(f(x)))`. The clock says what "least" is measured on. For the first candidate that SUCCEEDS in source order, write `a() ?? b()`.
   |
15 |   let (exact_cost, exact_result) = fan.race(compute.ms(1)) { exact(n) }
   |                                    ^^^
error[E027]: fan.race was renamed to fan.min, and the clock argument is required
  --> /tmp/dojo-race-strategies-0.almd:16:44
  in fan.race
  here: let (heuristic_cost, heuristic_result) = fan.race(compute.ms(1)) { heuristic(n) }
  hint: `fan.min(compute.ms(5)) { a(), b() }` picks the branch that spends the LEAST deterministic computation within the budget (ties go to source order); a dynamic list is `fan.min(compute.ms(5), xs, (x) => ok(f(x)))`. The clock says what "least" is measured on. For the first candidate that SUCCEEDS in source order, write `a() ?? b()`.
   |
16 |   let (heuristic_cost, heuristic_result) = fan.race(compute.ms(1)) { heuristic(n) }
   |                                            ^^^
error: if requires 'then', not a brace block
  --> /tmp/dojo-race-strategies-0.almd:17:35
  in if
  here: if exact_cost <= heuristic_cost {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
17 |   if exact_cost <= heuristic_cost {
   |                                   ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-race-strategies-0.almd:19:42
  in if
  here: } else if heuristic_cost <= exact_cost {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
19 |   } else if heuristic_cost <= exact_cost {
   |                                          ^

7 error(s) found
FAILED: /tmp/dojo-race-strategies-0.almd
  parse error: Almide has no compound assignment
  parse error: Almide has no compound assignment
  parse error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 7:3 (got Ident 'acc')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-race-strategies-0.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (FAIL)

```almide
fn exact(n: Int) -> Int = {
  let acc = 0
  let i = 0
  while i < n {
    acc = acc + i
    i = i + 1
  }
  acc
}

fn heuristic(n: Int) -> Int = {
  n * (n - 1) / 2
}

effect fn best_effort(n: Int) -> Int = {
  let (exact_cost, exact_result) = fan.min(compute.ms(1), { exact(n) })
  let (heuristic_cost, heuristic_result) = fan.min(compute.ms(1), { heuristic(n) })
  if exact_cost <= heuristic_cost then exact_result else heuristic_result
}
```

**Diagnostic:**

```
error: fan.min takes a BLOCK of arms, not thunk arguments, at line 16:57
  --> /tmp/dojo-race-strategies-1.almd:16:57
  here: let (exact_cost, exact_result) = fan.min(compute.ms(1), { exact(n) })
  hint: fan.min(compute.ms(5)) { exact(p), heuristic(p) } — arms are expressions separated by `,` or a newline, no `() =>` wrappers; a dynamic list goes through the mapper form fan.min(xs, (x) => ok(work(x)))
   |
16 |   let (exact_cost, exact_result) = fan.min(compute.ms(1), { exact(n) })
   |                                                         ^
error: fan.min takes a BLOCK of arms, not thunk arguments, at line 17:65
  --> /tmp/dojo-race-strategies-1.almd:17:65
  here: let (heuristic_cost, heuristic_result) = fan.min(compute.ms(1), { heuristic(n) })
  hint: fan.min(compute.ms(5)) { exact(p), heuristic(p) } — arms are expressions separated by `,` or a newline, no `() =>` wrappers; a dynamic list goes through the mapper form fan.min(xs, (x) => ok(work(x)))
   |
17 |   let (heuristic_cost, heuristic_result) = fan.min(compute.ms(1), { heuristic(n) })
   |                                                                 ^
error[E009]: cannot reassign immutable binding 'acc'
  --> /tmp/dojo-race-strategies-1.almd:5:17
  in acc = ...
  here: acc = acc + i
  hint: Use 'var acc = ...' instead of 'let acc = ...' to declare a mutable variable
  try:
      // let acc = ...  →  var acc = ...
      var acc = <initial value>
  |
2 |   let acc = 0
  |   ------------------- 'acc' declared here
...
5 |     acc = acc + i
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
  parse error: fan.min takes a BLOCK of arms, not thunk arguments, at line 16:57
  parse error: fan.min takes a BLOCK of arms, not thunk arguments, at line 17:65
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-race-strategies-1.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 3 (FAIL)

```almide
fn exact(n: Int) -> Int = {
  var acc = 0
  var i = 0
  while i < n {
    acc = acc + i
    i = i + 1
  }
  acc
}

fn heuristic(n: Int) -> Int = {
  n * (n - 1) / 2
}

effect fn best_effort(n: Int) -> Int = {
  let (exact_cost, exact_result) = fan.min(compute.ms(1), exact(n))
  let (heuristic_cost, heuristic_result) = fan.min(compute.ms(1), heuristic(n))
  if exact_cost <= heuristic_cost then exact_result else heuristic_result
}
```

**Diagnostic:**

```
error: fan.min takes a BLOCK of arms, not thunk arguments, at line 16:57
  --> /tmp/dojo-race-strategies-2.almd:16:57
  here: let (exact_cost, exact_result) = fan.min(compute.ms(1), exact(n))
  hint: fan.min(compute.ms(5)) { exact(p), heuristic(p) } — arms are expressions separated by `,` or a newline, no `() =>` wrappers; a dynamic list goes through the mapper form fan.min(xs, (x) => ok(work(x)))
   |
16 |   let (exact_cost, exact_result) = fan.min(compute.ms(1), exact(n))
   |                                                         ^
error: fan.min takes a BLOCK of arms, not thunk arguments, at line 17:65
  --> /tmp/dojo-race-strategies-2.almd:17:65
  here: let (heuristic_cost, heuristic_result) = fan.min(compute.ms(1), heuristic(n))
  hint: fan.min(compute.ms(5)) { exact(p), heuristic(p) } — arms are expressions separated by `,` or a newline, no `() =>` wrappers; a dynamic list goes through the mapper form fan.min(xs, (x) => ok(work(x)))
   |
17 |   let (heuristic_cost, heuristic_result) = fan.min(compute.ms(1), heuristic(n))
   |                                                                 ^

2 error(s) found
FAILED: /tmp/dojo-race-strategies-2.almd
  parse error: fan.min takes a BLOCK of arms, not thunk arguments, at line 16:57
  parse error: fan.min takes a BLOCK of arms, not thunk arguments, at line 17:65
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-race-strategies-2.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 4 (FAIL)

```almide
fn exact(n: Int) -> Int = {
  var acc = 0
  var i = 0
  while i < n {
    acc = acc + i
    i = i + 1
  }
  acc
}

fn heuristic(n: Int) -> Int = {
  n * (n - 1) / 2
}

effect fn best_effort(n: Int) -> Int = {
  let (exact_cost, exact_result) = fan.min(compute.ms(1)) { exact(n); heuristic(n) }
  if exact_cost <= heuristic_cost then exact_result else heuristic_result
}

fn best_effort(n: Int) -> Int = {
  let (exact_cost, exact_result) = fan.min(compute.ms(1)) { exact(n); heuristic(n) }
  let (heuristic_cost, heuristic_result) = exact_result
  if exact_cost <= heuristic_cost then exact_result else heuristic_result
}
```

**Diagnostic:**

```
error: fan.min arms are separated by `,` or a newline, not `;`, at line 16:69
  --> /tmp/dojo-race-strategies-3.almd:16:69
  here: let (exact_cost, exact_result) = fan.min(compute.ms(1)) { exact(n); heuristic(n) }
  hint: arms run as parallel siblings — `;` is the sequencing separator and stays legal only INSIDE a block arm: { let x = f(); g(x) }
   |
16 |   let (exact_cost, exact_result) = fan.min(compute.ms(1)) { exact(n); heuristic(n) }
   |                                                                     ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 17:3 (got If 'if')
  --> /tmp/dojo-race-strategies-3.almd:17:3
  here: if exact_cost <= heuristic_cost then exact_result else heuristic_result
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
17 |   if exact_cost <= heuristic_cost then exact_result else heuristic_result
   |   ^
error: fan.min arms are separated by `,` or a newline, not `;`, at line 21:69
  --> /tmp/dojo-race-strategies-3.almd:21:69
  here: let (exact_cost, exact_result) = fan.min(compute.ms(1)) { exact(n); heuristic(n) }
  hint: arms run as parallel siblings — `;` is the sequencing separator and stays legal only INSIDE a block arm: { let x = f(); g(x) }
   |
21 |   let (exact_cost, exact_result) = fan.min(compute.ms(1)) { exact(n); heuristic(n) }
   |                                                                     ^
error: Expected name at line 22:7 (got LParen '(')
  --> /tmp/dojo-race-strategies-3.almd:22:7
  here: let (heuristic_cost, heuristic_result) = exact_result
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
22 |   let (heuristic_cost, heuristic_result) = exact_result
   |       ^

4 error(s) found
FAILED: /tmp/dojo-race-strategies-3.almd
  parse error: fan.min arms are separated by `,` or a newline, not `;`, at line 16:69
  parse error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 17:3 (got If 'if')
  parse error: fan.min arms are separated by `,` or a newline, not `;`, at line 21:69
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-race-strategies-3.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
