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
  while acc < n {
    acc += 1
  }
  acc
}

fn heuristic(n: Int) -> Int = {
  n * (n - 1) / 2
}

effect fn best_effort(n: Int) -> Int = {
  let start = env.now()
  let result = fan.race(compute.ms(1)) {
    exact(n);
    heuristic(n)
  }
  let end = env.now()
  if result.is_empty() {
    -1
  } else {
    result.min_by(|a, b| a.cost() - b.cost()).unwrap()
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
  --> /tmp/dojo-race-strategies-0.almd:15:16
  in fan.race
  here: let result = fan.race(compute.ms(1)) {
  hint: `fan.min(compute.ms(5)) { a(), b() }` picks the branch that spends the LEAST deterministic computation within the budget (ties go to source order); a dynamic list is `fan.min(compute.ms(5), xs, (x) => ok(f(x)))`. The clock says what "least" is measured on. For the first candidate that SUCCEEDS in source order, write `a() ?? b()`.
   |
15 |   let result = fan.race(compute.ms(1)) {
   |                ^^^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 20:3 (got If 'if')
  --> /tmp/dojo-race-strategies-0.almd:20:3
  here: if result.is_empty() {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
20 |   if result.is_empty() {
   |   ^
error[E003]: undefined variable 'env'
  --> /tmp/dojo-race-strategies-0.almd:19:13
  in variable env
  here: let end = env.now()
  hint: Add `import env` (stdlib: environment variables)
Or run `almide fmt` to auto-add missing imports
  try:
      import env
   |
19 |   let end = env.now()
   |             ^^^
error[E025]: cannot infer a concrete type for this expression (type ?4)
  --> /tmp/dojo-race-strategies-0.almd:19:13
  in this expression with an unconstrained type
  here: let end = env.now()
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: Int = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
   |
19 |   let end = env.now()
   |             ^^^^^^^^^

6 error(s) found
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
  import env
  let start = env.now()
  let result = fan.min(compute.ms(1)) {
    exact(n);
    heuristic(n)
  }
  let end = env.now()
  if result.is_empty() {
    -1
  } else {
    result.min_by(|a, b| a.cost() - b.cost()).unwrap()
  }
}
```

**Diagnostic:**

```
error: Expected expression at line 14:3 (got Import 'import')
  --> /tmp/dojo-race-strategies-1.almd:14:3
  here: import env
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
14 |   import env
   |   ^
error: fan.min arms are separated by `,` or a newline, not `;`, at line 17:13
  --> /tmp/dojo-race-strategies-1.almd:17:13
  here: exact(n);
  hint: arms run as parallel siblings — `;` is the sequencing separator and stays legal only INSIDE a block arm: { let x = f(); g(x) }
   |
17 |     exact(n);
   |             ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 21:3 (got If 'if')
  --> /tmp/dojo-race-strategies-1.almd:21:3
  here: if result.is_empty() {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
21 |   if result.is_empty() {
   |   ^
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
error[E003]: undefined variable 'env'
  --> /tmp/dojo-race-strategies-1.almd:20:13
  in variable env
  here: let end = env.now()
  hint: Add `import env` (stdlib: environment variables)
Or run `almide fmt` to auto-add missing imports
  try:
      import env
   |
20 |   let end = env.now()
   |             ^^^
error[E025]: cannot infer a concrete type for this expression (type ?5)
  --> /tmp/dojo-race-strategies-1.almd:20:13
  in this expression with an unconstrained type
  here: let end = env.now()
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: Int = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
   |
20 |   let end = env.now()
   |             ^^^^^^^^^

6 error(s) found
FAILED: /tmp/dojo-race-strategies-1.almd
  parse error: Expected expression at line 14:3 (got Import 'import')
  parse error: fan.min arms are separated by `,` or a newline, not `;`, at line 17:13
  parse error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 21:3 (got If 'if')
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
  import env
  let start = env.now()
  let result = fan.min(compute.ms(1)) {
    exact(n);
    heuristic(n)
  }
  let end = env.now()
  if result.is_empty() {
    -1
  } else {
    result.min_by(|a, b| a.cost() - b.cost()).unwrap()
  }
}
```

**Diagnostic:**

```
error: Expected expression at line 14:3 (got Import 'import')
  --> /tmp/dojo-race-strategies-2.almd:14:3
  here: import env
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
14 |   import env
   |   ^
error: fan.min arms are separated by `,` or a newline, not `;`, at line 17:13
  --> /tmp/dojo-race-strategies-2.almd:17:13
  here: exact(n);
  hint: arms run as parallel siblings — `;` is the sequencing separator and stays legal only INSIDE a block arm: { let x = f(); g(x) }
   |
17 |     exact(n);
   |             ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 21:3 (got If 'if')
  --> /tmp/dojo-race-strategies-2.almd:21:3
  here: if result.is_empty() {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
21 |   if result.is_empty() {
   |   ^
error[E003]: undefined variable 'env'
  --> /tmp/dojo-race-strategies-2.almd:20:13
  in variable env
  here: let end = env.now()
  hint: Add `import env` (stdlib: environment variables)
Or run `almide fmt` to auto-add missing imports
  try:
      import env
   |
20 |   let end = env.now()
   |             ^^^
error[E025]: cannot infer a concrete type for this expression (type ?5)
  --> /tmp/dojo-race-strategies-2.almd:20:13
  in this expression with an unconstrained type
  here: let end = env.now()
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: Int = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
   |
20 |   let end = env.now()
   |             ^^^^^^^^^

5 error(s) found
FAILED: /tmp/dojo-race-strategies-2.almd
  parse error: Expected expression at line 14:3 (got Import 'import')
  parse error: fan.min arms are separated by `,` or a newline, not `;`, at line 17:13
  parse error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 21:3 (got If 'if')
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
  import env
  let start = env.now()
  let result = fan.min(compute.ms(1)) {
    exact(n);
    heuristic(n)
  }
  let end = env.now()
  if result.is_empty() {
    -1
  } else {
    result.min_by(|a, b| a.cost() - b.cost()).unwrap()
  }
}
```

**Diagnostic:**

```
error: Expected expression at line 14:3 (got Import 'import')
  --> /tmp/dojo-race-strategies-3.almd:14:3
  here: import env
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
14 |   import env
   |   ^
error: fan.min arms are separated by `,` or a newline, not `;`, at line 17:13
  --> /tmp/dojo-race-strategies-3.almd:17:13
  here: exact(n);
  hint: arms run as parallel siblings — `;` is the sequencing separator and stays legal only INSIDE a block arm: { let x = f(); g(x) }
   |
17 |     exact(n);
   |             ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 21:3 (got If 'if')
  --> /tmp/dojo-race-strategies-3.almd:21:3
  here: if result.is_empty() {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
21 |   if result.is_empty() {
   |   ^
error[E003]: undefined variable 'env'
  --> /tmp/dojo-race-strategies-3.almd:20:13
  in variable env
  here: let end = env.now()
  hint: Add `import env` (stdlib: environment variables)
Or run `almide fmt` to auto-add missing imports
  try:
      import env
   |
20 |   let end = env.now()
   |             ^^^
error[E025]: cannot infer a concrete type for this expression (type ?5)
  --> /tmp/dojo-race-strategies-3.almd:20:13
  in this expression with an unconstrained type
  here: let end = env.now()
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: Int = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
   |
20 |   let end = env.now()
   |             ^^^^^^^^^

5 error(s) found
FAILED: /tmp/dojo-race-strategies-3.almd
  parse error: Expected expression at line 14:3 (got Import 'import')
  parse error: fan.min arms are separated by `,` or a newline, not `;`, at line 17:13
  parse error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 21:3 (got If 'if')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-race-strategies-3.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
