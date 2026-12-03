# race-strategies

- **model**: `cf:@cf/meta/llama-3.1-8b-instruct`
- **state**: `measured`
- **success**: no
- **retries**: 3
- **category**: compile-error
- **diagnostic code**: `E013`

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
  let (exact_cost, exact_result) = compute.ms(1) { exact(n) }
  let (heuristic_cost, heuristic_result) = compute.ms(1) { heuristic(n) }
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
error[E001]: tuple pattern requires a tuple value, got Compute
  --> /tmp/dojo-race-strategies-0.almd:14:47
  in tuple destructure
  here: let (exact_cost, exact_result) = compute.ms(1) { exact(n) }
  hint: Destructure only tuples: `let (a, b) = pair`
   |
14 |   let (exact_cost, exact_result) = compute.ms(1) { exact(n) }
   |                                               ^
error[E001]: tuple pattern requires a tuple value, got Compute
  --> /tmp/dojo-race-strategies-0.almd:15:55
  in tuple destructure
  here: let (heuristic_cost, heuristic_result) = compute.ms(1) { heuristic(n) }
  hint: Destructure only tuples: `let (a, b) = pair`
   |
15 |   let (heuristic_cost, heuristic_result) = compute.ms(1) { heuristic(n) }
   |                                                       ^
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

7 error(s) found
FAILED: /tmp/dojo-race-strategies-0.almd
  parse error: Assignments return Unit and can't appear here
  parse error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 6:3 (got Ident 'acc')
  parse error: if requires 'then', not a brace block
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
  let (exact_cost, exact_result) = compute.ms(1) { exact(n) }
  let (heuristic_cost, heuristic_result) = compute.ms(1) { heuristic(n) }
  if exact_cost <= heuristic_cost then exact_result else if heuristic_cost <= exact_cost then heuristic_result else -1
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
error[E001]: tuple pattern requires a tuple value, got Compute
  --> /tmp/dojo-race-strategies-1.almd:14:47
  in tuple destructure
  here: let (exact_cost, exact_result) = compute.ms(1) { exact(n) }
  hint: Destructure only tuples: `let (a, b) = pair`
   |
14 |   let (exact_cost, exact_result) = compute.ms(1) { exact(n) }
   |                                               ^
error[E001]: tuple pattern requires a tuple value, got Compute
  --> /tmp/dojo-race-strategies-1.almd:15:55
  in tuple destructure
  here: let (heuristic_cost, heuristic_result) = compute.ms(1) { heuristic(n) }
  hint: Destructure only tuples: `let (a, b) = pair`
   |
15 |   let (heuristic_cost, heuristic_result) = compute.ms(1) { heuristic(n) }
   |                                                       ^

3 error(s) found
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
  let (exact_cost, exact_result) = compute.ms(1) { exact(n) }
  let (heuristic_cost, heuristic_result) = compute.ms(1) { heuristic(n) }
  if exact_cost <= heuristic_cost then exact_result else if heuristic_cost <= exact_cost then heuristic_result else -1
}
```

**Diagnostic:**

```
error[E001]: tuple pattern requires a tuple value, got Compute
  --> /tmp/dojo-race-strategies-2.almd:14:47
  in tuple destructure
  here: let (exact_cost, exact_result) = compute.ms(1) { exact(n) }
  hint: Destructure only tuples: `let (a, b) = pair`
   |
14 |   let (exact_cost, exact_result) = compute.ms(1) { exact(n) }
   |                                               ^
error[E001]: tuple pattern requires a tuple value, got Compute
  --> /tmp/dojo-race-strategies-2.almd:15:55
  in tuple destructure
  here: let (heuristic_cost, heuristic_result) = compute.ms(1) { heuristic(n) }
  hint: Destructure only tuples: `let (a, b) = pair`
   |
15 |   let (heuristic_cost, heuristic_result) = compute.ms(1) { heuristic(n) }
   |                                                       ^

2 error(s) found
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
  let (exact_cost, exact_result) = compute.ms(1).run { exact(n) }
  let (heuristic_cost, heuristic_result) = compute.ms(1).run { heuristic(n) }
  if exact_cost <= heuristic_cost then exact_result else if heuristic_cost <= exact_cost then heuristic_result else -1
}
```

**Diagnostic:**

```
error[E013]: no field 'run' on Compute — the type has no fields
  --> /tmp/dojo-race-strategies-3.almd:14:47
  in field access .run
  here: let (exact_cost, exact_result) = compute.ms(1).run { exact(n) }
  hint: Almide values outside records have no fields. Use the type's stdlib module functions instead.
   |
14 |   let (exact_cost, exact_result) = compute.ms(1).run { exact(n) }
   |                                               ^
error[E013]: no field 'run' on Compute — the type has no fields
  --> /tmp/dojo-race-strategies-3.almd:15:55
  in field access .run
  here: let (heuristic_cost, heuristic_result) = compute.ms(1).run { heuristic(n) }
  hint: Almide values outside records have no fields. Use the type's stdlib module functions instead.
   |
15 |   let (heuristic_cost, heuristic_result) = compute.ms(1).run { heuristic(n) }
   |                                                       ^

2 error(s) found
FAILED: /tmp/dojo-race-strategies-3.almd
Compile error for /tmp/dojo-race-strategies-3.almd:
compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
