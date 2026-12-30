# race-strategies

- **model**: `cf:@cf/meta/llama-3.1-8b-instruct`
- **state**: `measured`
- **success**: no
- **retries**: 3
- **category**: unknown

## Attempts

### Attempt 1 (FAIL)

```almide
fn exact(n: Int) -> Int = {
  let mut sum = 0;
  let i = n - 1;
  while i >= 0 {
    sum += i;
    i -= 1;
  }
  sum
}

fn heuristic(n: Int) -> Int = {
  n * (n - 1) / 2
}

effect fn best_effort(n: Int) -> Int = {
  let start = env.now();
  let result = fan.race(compute.ms(1)) {
    exact(n);
    heuristic(n)
  };
  let end = env.now();
  if result.is_none() {
    -1
  } else {
    result.unwrap()
  }
}
```

**Diagnostic:**

```
error: 'let mut' is not valid in Almide
  --> /tmp/dojo-race-strategies-0.almd:2:7
  in let mut
  here: let mut sum = 0;
  hint: Use 'var' for mutable variables. Example: var x = 0
  try:
      var x = 0
  |
2 |   let mut sum = 0;
  |       ^^^
error: Almide has no compound assignment
  --> /tmp/dojo-race-strategies-0.almd:5:10
  in assignment
  here: sum += i;
  hint: Write the target on both sides: `sum = sum + ...`.
  |
5 |     sum += i;
  |          ^
error: Almide has no compound assignment
  --> /tmp/dojo-race-strategies-0.almd:6:8
  in assignment
  here: i -= 1;
  hint: Write the target on both sides: `i = i - ...`.
  |
6 |     i -= 1;
  |        ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 8:3 (got Ident 'sum')
  --> /tmp/dojo-race-strategies-0.almd:8:3
  here: sum
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
  |
8 |   sum
  |   ^
error[E027]: fan.race was renamed to fan.min, and the clock argument is required
  --> /tmp/dojo-race-strategies-0.almd:17:16
  in fan.race
  here: let result = fan.race(compute.ms(1)) {
  hint: `fan.min(compute.ms(5)) { a(), b() }` picks the branch that spends the LEAST deterministic computation within the budget (ties go to source order); a dynamic list is `fan.min(compute.ms(5), xs, (x) => ok(f(x)))`. The clock says what "least" is measured on. For the first candidate that SUCCEEDS in source order, write `a() ?? b()`.
   |
17 |   let result = fan.race(compute.ms(1)) {
   |                ^^^
error: Semicolons are not used in Almide at line 20:4
  --> /tmp/dojo-race-strategies-0.almd:20:4
  here: };
  hint: Remove the ';'. Almide uses newlines to separate statements.
   |
20 |   };
   |    ^

6 error(s) found
FAILED: /tmp/dojo-race-strategies-0.almd
  parse error: 'let mut' is not valid in Almide
  parse error: Almide has no compound assignment
  parse error: Almide has no compound assignment
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-race-strategies-0.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (FAIL)

```almide
fn exact(n: Int) -> Int = {
  var sum = 0;
  var i = n - 1;
  while i >= 0 {
    sum = sum + i;
    i = i - 1;
  }
  sum
}

fn heuristic(n: Int) -> Int = {
  n * (n - 1) / 2
}

effect fn best_effort(n: Int) -> Int = {
  let start = env.now();
  let result = fan.min(compute.ms(1), { exact(n) }, { heuristic(n) });
  let end = env.now();
  if result.is_none() {
    -1
  } else {
    result.unwrap()
  }
}
```

**Diagnostic:**

```
error: fan.min takes a BLOCK of arms, not thunk arguments, at line 17:37
  --> /tmp/dojo-race-strategies-1.almd:17:37
  here: let result = fan.min(compute.ms(1), { exact(n) }, { heuristic(n) });
  hint: fan.min(compute.ms(5)) { exact(p), heuristic(p) } — arms are expressions separated by `,` or a newline, no `() =>` wrappers; a dynamic list goes through the mapper form fan.min(xs, (x) => ok(work(x)))
   |
17 |   let result = fan.min(compute.ms(1), { exact(n) }, { heuristic(n) });
   |                                     ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-race-strategies-1.almd:19:23
  in if
  here: if result.is_none() {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
19 |   if result.is_none() {
   |                       ^

2 error(s) found
FAILED: /tmp/dojo-race-strategies-1.almd
  parse error: fan.min takes a BLOCK of arms, not thunk arguments, at line 17:37
  parse error: if requires 'then', not a brace block
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-race-strategies-1.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 3 (FAIL)

```almide
fn exact(n: Int) -> Int = {
  var sum = 0;
  var i = n - 1;
  while i >= 0 {
    sum = sum + i;
    i = i - 1;
  }
  sum
}

fn heuristic(n: Int) -> Int = {
  n * (n - 1) / 2
}

effect fn best_effort(n: Int) -> Int = {
  let start = env.now();
  let result = fan.min(compute.ms(1), exact(n), heuristic(n));
  let end = env.now();
  if result.is_none() then -1 else result.unwrap()
}
```

**Diagnostic:**

```
error: fan.min takes a BLOCK of arms, not thunk arguments, at line 17:37
  --> /tmp/dojo-race-strategies-2.almd:17:37
  here: let result = fan.min(compute.ms(1), exact(n), heuristic(n));
  hint: fan.min(compute.ms(5)) { exact(p), heuristic(p) } — arms are expressions separated by `,` or a newline, no `() =>` wrappers; a dynamic list goes through the mapper form fan.min(xs, (x) => ok(work(x)))
   |
17 |   let result = fan.min(compute.ms(1), exact(n), heuristic(n));
   |                                     ^

1 error(s) found
FAILED: /tmp/dojo-race-strategies-2.almd
  parse error: fan.min takes a BLOCK of arms, not thunk arguments, at line 17:37
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-race-strategies-2.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 4 (FAIL)

```almide
fn exact(n: Int) -> Int = {
  var sum = 0;
  var i = n - 1;
  while i >= 0 {
    sum = sum + i;
    i = i - 1;
  }
  sum
}

fn heuristic(n: Int) -> Int = {
  n * (n - 1) / 2
}

effect fn best_effort(n: Int) -> Int = {
  let start = env.now();
  let result = fan.min(compute.ms(1), {
    exact(n);
    heuristic(n)
  });
  let end = env.now();
  if result.is_none() then -1 else result.unwrap()
}
```

**Diagnostic:**

```
error: fan.min takes a BLOCK of arms, not thunk arguments, at line 17:37
  --> /tmp/dojo-race-strategies-3.almd:17:37
  here: let result = fan.min(compute.ms(1), {
  hint: fan.min(compute.ms(5)) { exact(p), heuristic(p) } — arms are expressions separated by `,` or a newline, no `() =>` wrappers; a dynamic list goes through the mapper form fan.min(xs, (x) => ok(work(x)))
   |
17 |   let result = fan.min(compute.ms(1), {
   |                                     ^

1 error(s) found
FAILED: /tmp/dojo-race-strategies-3.almd
  parse error: fan.min takes a BLOCK of arms, not thunk arguments, at line 17:37
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-race-strategies-3.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
