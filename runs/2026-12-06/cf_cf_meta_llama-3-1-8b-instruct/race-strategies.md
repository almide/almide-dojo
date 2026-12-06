# race-strategies

- **model**: `cf:@cf/meta/llama-3.1-8b-instruct`
- **state**: `measured`
- **success**: no
- **retries**: 3
- **category**: name-error
- **diagnostic code**: `E003`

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
error: Assignments return Unit and can't appear here
  --> /tmp/dojo-race-strategies-0.almd:4:10
  in assignment-in-expr
  here: acc += 1
  hint: Almide assignment `x = 5` is a statement, not an expression. Use separate statements: `x = 5; let r = x` — or pick the value directly: `let r = 5`.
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
  --> /tmp/dojo-race-strategies-0.almd:14:36
  in fan.race
  here: let (exact_cost, exact_result) = fan.race(compute.ms(1)) { exact(n) }
  hint: `fan.min(compute.ms(5)) { a(), b() }` picks the branch that spends the LEAST deterministic computation within the budget (ties go to source order); a dynamic list is `fan.min(compute.ms(5), xs, (x) => ok(f(x)))`. The clock says what "least" is measured on. For the first candidate that SUCCEEDS in source order, write `a() ?? b()`.
   |
14 |   let (exact_cost, exact_result) = fan.race(compute.ms(1)) { exact(n) }
   |                                    ^^^
error[E027]: fan.race was renamed to fan.min, and the clock argument is required
  --> /tmp/dojo-race-strategies-0.almd:15:44
  in fan.race
  here: let (heuristic_cost, heuristic_result) = fan.race(compute.ms(1)) { heuristic(n) }
  hint: `fan.min(compute.ms(5)) { a(), b() }` picks the branch that spends the LEAST deterministic computation within the budget (ties go to source order); a dynamic list is `fan.min(compute.ms(5), xs, (x) => ok(f(x)))`. The clock says what "least" is measured on. For the first candidate that SUCCEEDS in source order, write `a() ?? b()`.
   |
15 |   let (heuristic_cost, heuristic_result) = fan.race(compute.ms(1)) { heuristic(n) }
   |                                            ^^^
error: if requires 'then', not a brace block
  --> /tmp/dojo-race-strategies-0.almd:16:35
  in if
  here: if exact_cost <= heuristic_cost {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
16 |   if exact_cost <= heuristic_cost {
   |                                   ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-race-strategies-0.almd:18:42
  in if
  here: } else if heuristic_cost <= exact_cost {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
18 |   } else if heuristic_cost <= exact_cost {
   |                                          ^
error[E001]: tuple pattern requires a tuple value, got Result[Int, String]
  --> /tmp/dojo-race-strategies-0.almd:14:68
  in tuple destructure
  here: let (exact_cost, exact_result) = fan.race(compute.ms(1)) { exact(n) }
  hint: Destructure only tuples: `let (a, b) = pair`
   |
14 |   let (exact_cost, exact_result) = fan.race(compute.ms(1)) { exact(n) }
   |                                                                    ^
error[E001]: tuple pattern requires a tuple value, got Result[Int, String]
  --> /tmp/dojo-race-strategies-0.almd:15:80
  in tuple destructure
  here: let (heuristic_cost, heuristic_result) = fan.race(compute.ms(1)) { heuristic(n) }
  hint: Destructure only tuples: `let (a, b) = pair`
   |
15 |   let (heuristic_cost, heuristic_result) = fan.race(compute.ms(1)) { heuristic(n) }
   |                                                                                ^
error[E001]: type mismatch in fn 'exact': expected Int but got Unit
  --> /tmp/dojo-race-strategies-0.almd:2:13
  in fn 'exact'
  here: let acc = 0
  hint: Fix the expression type or change the expected type
  try:
      // fn body ends with a statement (returns Unit); add a final expression that evaluates to Int:
      //   let tmp = <computation>
      //   tmp                            // <-- the returned value
      // Or inline:
      //   <expression>                   // must have type Int
  |
2 |   let acc = 0
  |             ^

9 error(s) found
FAILED: /tmp/dojo-race-strategies-0.almd
  parse error: Assignments return Unit and can't appear here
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
  let (exact_cost, exact_result) = fan.min(compute.ms(1), { exact(n) })
  let (heuristic_cost, heuristic_result) = fan.min(compute.ms(1), { heuristic(n) })
  if exact_cost <= heuristic_cost then exact_result else if heuristic_cost <= exact_cost then heuristic_result else -1
}
```

**Diagnostic:**

```
error: fan.min takes a BLOCK of arms, not thunk arguments, at line 14:57
  --> /tmp/dojo-race-strategies-1.almd:14:57
  here: let (exact_cost, exact_result) = fan.min(compute.ms(1), { exact(n) })
  hint: fan.min(compute.ms(5)) { exact(p), heuristic(p) } — arms are expressions separated by `,` or a newline, no `() =>` wrappers; a dynamic list goes through the mapper form fan.min(xs, (x) => ok(work(x)))
   |
14 |   let (exact_cost, exact_result) = fan.min(compute.ms(1), { exact(n) })
   |                                                         ^
error: fan.min takes a BLOCK of arms, not thunk arguments, at line 15:65
  --> /tmp/dojo-race-strategies-1.almd:15:65
  here: let (heuristic_cost, heuristic_result) = fan.min(compute.ms(1), { heuristic(n) })
  hint: fan.min(compute.ms(5)) { exact(p), heuristic(p) } — arms are expressions separated by `,` or a newline, no `() =>` wrappers; a dynamic list goes through the mapper form fan.min(xs, (x) => ok(work(x)))
   |
15 |   let (heuristic_cost, heuristic_result) = fan.min(compute.ms(1), { heuristic(n) })
   |                                                                 ^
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
error[E003]: undefined variable 'exact_cost'
  --> /tmp/dojo-race-strategies-1.almd:16:6
  in variable exact_cost
  here: if exact_cost <= heuristic_cost then exact_result else if heuristic_cost <= exact_cost then heuristic_result else -1
  hint: Did you mean `exact`?
  try:
      exact
   |
16 |   if exact_cost <= heuristic_cost then exact_result else if heuristic_cost <= exact_cost then heuristic_result else -1
   |      ^^^^^^^^^^
error[E003]: undefined variable 'heuristic_cost'
  --> /tmp/dojo-race-strategies-1.almd:16:20
  in variable heuristic_cost
  here: if exact_cost <= heuristic_cost then exact_result else if heuristic_cost <= exact_cost then heuristic_result else -1
  hint: Did you mean `heuristic`?
  try:
      heuristic
   |
16 |   if exact_cost <= heuristic_cost then exact_result else if heuristic_cost <= exact_cost then heuristic_result else -1
   |                    ^^^^^^^^^^^^^^
error[E003]: undefined variable 'exact_result'
  --> /tmp/dojo-race-strategies-1.almd:16:40
  in variable exact_result
  here: if exact_cost <= heuristic_cost then exact_result else if heuristic_cost <= exact_cost then heuristic_result else -1
  hint: Check the variable name
   |
16 |   if exact_cost <= heuristic_cost then exact_result else if heuristic_cost <= exact_cost then heuristic_result else -1
   |                                        ^^^^^^^^^^^^
error[E003]: undefined variable 'heuristic_cost'
  --> /tmp/dojo-race-strategies-1.almd:16:61
  in variable heuristic_cost
  here: if exact_cost <= heuristic_cost then exact_result else if heuristic_cost <= exact_cost then heuristic_result else -1
  hint: Did you mean `heuristic`?
  try:
      heuristic
   |
16 |   if exact_cost <= heuristic_cost then exact_result else if heuristic_cost <= exact_cost then heuristic_result else -1
   |                                                             ^^^^^^^^^^^^^^
error[E003]: undefined variable 'exact_cost'
  --> /tmp/dojo-race-strategies-1.almd:16:79
  in variable exact_cost
  here: if exact_cost <= heuristic_cost then exact_result else if heuristic_cost <= exact_cost then heuristic_result else -1
  hint: Did you mean `exact`?
  try:
      exact
   |
16 |   if exact_cost <= heuristic_cost then exact_result else if heuristic_cost <= exact_cost then heuristic_result else -1
   |                                                                               ^^^^^^^^^^
error[E003]: undefined variable 'heuristic_result'
  --> /tmp/dojo-race-strategies-1.almd:16:95
  in variable heuristic_result
  here: if exact_cost <= heuristic_cost then exact_result else if heuristic_cost <= exact_cost then heuristic_result else -1
  hint: Did you mean `heuristic`?
  try:
      heuristic
   |
16 |   if exact_cost <= heuristic_cost then exact_result else if heuristic_cost <= exact_cost then heuristic_result else -1
   |                                                                                               ^^^^^^^^^^^^^^^^

9 error(s) found
FAILED: /tmp/dojo-race-strategies-1.almd
  parse error: fan.min takes a BLOCK of arms, not thunk arguments, at line 14:57
  parse error: fan.min takes a BLOCK of arms, not thunk arguments, at line 15:65
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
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
  let (exact_cost, exact_result) = fan.min(compute.ms(1), { exact(n) })
  let (heuristic_cost, heuristic_result) = fan.min(compute.ms(1), { heuristic(n) })
  if exact_cost <= heuristic_cost then exact_result else if heuristic_cost <= exact_cost then heuristic_result else -1
}
```

**Diagnostic:**

```
error: fan.min takes a BLOCK of arms, not thunk arguments, at line 14:57
  --> /tmp/dojo-race-strategies-2.almd:14:57
  here: let (exact_cost, exact_result) = fan.min(compute.ms(1), { exact(n) })
  hint: fan.min(compute.ms(5)) { exact(p), heuristic(p) } — arms are expressions separated by `,` or a newline, no `() =>` wrappers; a dynamic list goes through the mapper form fan.min(xs, (x) => ok(work(x)))
   |
14 |   let (exact_cost, exact_result) = fan.min(compute.ms(1), { exact(n) })
   |                                                         ^
error: fan.min takes a BLOCK of arms, not thunk arguments, at line 15:65
  --> /tmp/dojo-race-strategies-2.almd:15:65
  here: let (heuristic_cost, heuristic_result) = fan.min(compute.ms(1), { heuristic(n) })
  hint: fan.min(compute.ms(5)) { exact(p), heuristic(p) } — arms are expressions separated by `,` or a newline, no `() =>` wrappers; a dynamic list goes through the mapper form fan.min(xs, (x) => ok(work(x)))
   |
15 |   let (heuristic_cost, heuristic_result) = fan.min(compute.ms(1), { heuristic(n) })
   |                                                                 ^
error[E003]: undefined variable 'exact_cost'
  --> /tmp/dojo-race-strategies-2.almd:16:6
  in variable exact_cost
  here: if exact_cost <= heuristic_cost then exact_result else if heuristic_cost <= exact_cost then heuristic_result else -1
  hint: Did you mean `exact`?
  try:
      exact
   |
16 |   if exact_cost <= heuristic_cost then exact_result else if heuristic_cost <= exact_cost then heuristic_result else -1
   |      ^^^^^^^^^^
error[E003]: undefined variable 'heuristic_cost'
  --> /tmp/dojo-race-strategies-2.almd:16:20
  in variable heuristic_cost
  here: if exact_cost <= heuristic_cost then exact_result else if heuristic_cost <= exact_cost then heuristic_result else -1
  hint: Did you mean `heuristic`?
  try:
      heuristic
   |
16 |   if exact_cost <= heuristic_cost then exact_result else if heuristic_cost <= exact_cost then heuristic_result else -1
   |                    ^^^^^^^^^^^^^^
error[E003]: undefined variable 'exact_result'
  --> /tmp/dojo-race-strategies-2.almd:16:40
  in variable exact_result
  here: if exact_cost <= heuristic_cost then exact_result else if heuristic_cost <= exact_cost then heuristic_result else -1
  hint: Check the variable name
   |
16 |   if exact_cost <= heuristic_cost then exact_result else if heuristic_cost <= exact_cost then heuristic_result else -1
   |                                        ^^^^^^^^^^^^
error[E003]: undefined variable 'heuristic_cost'
  --> /tmp/dojo-race-strategies-2.almd:16:61
  in variable heuristic_cost
  here: if exact_cost <= heuristic_cost then exact_result else if heuristic_cost <= exact_cost then heuristic_result else -1
  hint: Did you mean `heuristic`?
  try:
      heuristic
   |
16 |   if exact_cost <= heuristic_cost then exact_result else if heuristic_cost <= exact_cost then heuristic_result else -1
   |                                                             ^^^^^^^^^^^^^^
error[E003]: undefined variable 'exact_cost'
  --> /tmp/dojo-race-strategies-2.almd:16:79
  in variable exact_cost
  here: if exact_cost <= heuristic_cost then exact_result else if heuristic_cost <= exact_cost then heuristic_result else -1
  hint: Did you mean `exact`?
  try:
      exact
   |
16 |   if exact_cost <= heuristic_cost then exact_result else if heuristic_cost <= exact_cost then heuristic_result else -1
   |                                                                               ^^^^^^^^^^
error[E003]: undefined variable 'heuristic_result'
  --> /tmp/dojo-race-strategies-2.almd:16:95
  in variable heuristic_result
  here: if exact_cost <= heuristic_cost then exact_result else if heuristic_cost <= exact_cost then heuristic_result else -1
  hint: Did you mean `heuristic`?
  try:
      heuristic
   |
16 |   if exact_cost <= heuristic_cost then exact_result else if heuristic_cost <= exact_cost then heuristic_result else -1
   |                                                                                               ^^^^^^^^^^^^^^^^

8 error(s) found
FAILED: /tmp/dojo-race-strategies-2.almd
  parse error: fan.min takes a BLOCK of arms, not thunk arguments, at line 14:57
  parse error: fan.min takes a BLOCK of arms, not thunk arguments, at line 15:65
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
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
  let (exact_cost, exact_result) = fan.min(compute.ms(1), { exact(n) })
  let (heuristic_cost, heuristic_result) = fan.min(compute.ms(1), { heuristic(n) })
  let exact_cost = exact_cost
  let heuristic_cost = heuristic_cost
  let exact_result = exact_result
  let heuristic_result = heuristic_result
  if exact_cost <= heuristic_cost then exact_result else if heuristic_cost <= exact_cost then heuristic_result else -1
}
```

**Diagnostic:**

```
error: fan.min takes a BLOCK of arms, not thunk arguments, at line 14:57
  --> /tmp/dojo-race-strategies-3.almd:14:57
  here: let (exact_cost, exact_result) = fan.min(compute.ms(1), { exact(n) })
  hint: fan.min(compute.ms(5)) { exact(p), heuristic(p) } — arms are expressions separated by `,` or a newline, no `() =>` wrappers; a dynamic list goes through the mapper form fan.min(xs, (x) => ok(work(x)))
   |
14 |   let (exact_cost, exact_result) = fan.min(compute.ms(1), { exact(n) })
   |                                                         ^
error: fan.min takes a BLOCK of arms, not thunk arguments, at line 15:65
  --> /tmp/dojo-race-strategies-3.almd:15:65
  here: let (heuristic_cost, heuristic_result) = fan.min(compute.ms(1), { heuristic(n) })
  hint: fan.min(compute.ms(5)) { exact(p), heuristic(p) } — arms are expressions separated by `,` or a newline, no `() =>` wrappers; a dynamic list goes through the mapper form fan.min(xs, (x) => ok(work(x)))
   |
15 |   let (heuristic_cost, heuristic_result) = fan.min(compute.ms(1), { heuristic(n) })
   |                                                                 ^
error[E003]: undefined variable 'exact_cost'
  --> /tmp/dojo-race-strategies-3.almd:16:20
  in variable exact_cost
  here: let exact_cost = exact_cost
  hint: Did you mean `exact`?
  try:
      exact
   |
16 |   let exact_cost = exact_cost
   |                    ^^^^^^^^^^
error[E003]: undefined variable 'heuristic_cost'
  --> /tmp/dojo-race-strategies-3.almd:17:24
  in variable heuristic_cost
  here: let heuristic_cost = heuristic_cost
  hint: Did you mean `heuristic`?
  try:
      heuristic
   |
17 |   let heuristic_cost = heuristic_cost
   |                        ^^^^^^^^^^^^^^
error[E003]: undefined variable 'exact_result'
  --> /tmp/dojo-race-strategies-3.almd:18:22
  in variable exact_result
  here: let exact_result = exact_result
  hint: Did you mean `exact_cost`?
  try:
      exact_cost
   |
18 |   let exact_result = exact_result
   |                      ^^^^^^^^^^^^
error[E003]: undefined variable 'heuristic_result'
  --> /tmp/dojo-race-strategies-3.almd:19:26
  in variable heuristic_result
  here: let heuristic_result = heuristic_result
  hint: Did you mean `heuristic_cost`?
  try:
      heuristic_cost
   |
19 |   let heuristic_result = heuristic_result
   |                          ^^^^^^^^^^^^^^^^

6 error(s) found
FAILED: /tmp/dojo-race-strategies-3.almd
  parse error: fan.min takes a BLOCK of arms, not thunk arguments, at line 14:57
  parse error: fan.min takes a BLOCK of arms, not thunk arguments, at line 15:65
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-race-strategies-3.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
