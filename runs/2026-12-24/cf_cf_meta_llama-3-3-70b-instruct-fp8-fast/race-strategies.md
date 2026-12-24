# race-strategies

- **model**: `cf:@cf/meta/llama-3.3-70b-instruct-fp8-fast`
- **state**: `measured`
- **success**: yes
- **retries**: 3
- **category**: pass-retry

## Attempts

### Attempt 1 (FAIL)

```almide
import fan

fn exact(n: Int) -> Int = 
  let acc = ref 0 in
  while acc.get < n do
    acc.set(acc.get + acc.get)
  acc.get

fn heuristic(n: Int) -> Int = 
  n * (n - 1) / 2

effect fn best_effort(n: Int) -> Int = 
  fan.race(compute.ms(1)) { exact(n); heuristic(n) } 
  ?? -1
```

**Diagnostic:**

```
error: `in` does not start an expression: `let ... in <expr>` is OCaml/Haskell syntax
  --> /tmp/dojo-race-strategies-0.almd:4:19
  in let ... in
  here: let acc = ref 0 in
  hint: Almide has no `in`. Bindings are statements — one `let x = expr` per line inside a block `{ ... }` — and the block's last expression is its value. Delete the `in` and keep what follows it as the last line.
  try:
      {
          let x = 1
          let y = 2
          x + y
      }
  |
4 |   let acc = ref 0 in
  |                   ^^
error: `while ... do ... done` is Pascal/Ruby syntax
  --> /tmp/dojo-race-strategies-0.almd:5:21
  in while body
  here: while acc.get < n do
  hint: Almide uses `while cond { ... }` (curly braces). But `while` requires a `var` accumulator — pure/effect fns usually want recursion instead.
  try:
      // Almide `while` needs braces (not `do ... done`):
      var i = 0
      while cond(i) { i = i + 1 }
      
      // For pure fn, prefer recursion over `var` + while:
      fn loop(i: Int, acc: T) -> T =
      if !cond(i) then acc else loop(i + 1, next(acc, i))
  |
5 |   while acc.get < n do
  |                     ^^
error[E027]: fan.race was renamed to fan.min, and the clock argument is required
  --> /tmp/dojo-race-strategies-0.almd:13:3
  in fan.race
  here: fan.race(compute.ms(1)) { exact(n); heuristic(n) }
  hint: `fan.min(compute.ms(5)) { a(), b() }` picks the branch that spends the LEAST deterministic computation within the budget (ties go to source order); a dynamic list is `fan.min(compute.ms(5), xs, (x) => ok(f(x)))`. The clock says what "least" is measured on. For the first candidate that SUCCEEDS in source order, write `a() ?? b()`.
   |
13 |   fan.race(compute.ms(1)) { exact(n); heuristic(n) }
   |   ^^^
error: fan.race arms are separated by `,` or a newline, not `;`, at line 13:37
  --> /tmp/dojo-race-strategies-0.almd:13:37
  here: fan.race(compute.ms(1)) { exact(n); heuristic(n) }
  hint: arms run as parallel siblings — `;` is the sequencing separator and stays legal only INSIDE a block arm: { let x = f(); g(x) }
   |
13 |   fan.race(compute.ms(1)) { exact(n); heuristic(n) }
   |                                     ^

4 error(s) found
FAILED: /tmp/dojo-race-strategies-0.almd
  parse error: `in` does not start an expression: `let ... in <expr>` is OCaml/Haskell syntax
  parse error: `while ... do ... done` is Pascal/Ruby syntax
  parse error: fan.race was renamed to fan.min, and the clock argument is required
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-race-strategies-0.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (FAIL)

```almide
import fan

fn exact(n: Int) -> Int = 
  let acc = ref 0 in
  becomes 
fn exact(n: Int) -> Int = {
  let acc = ref 0
  while acc.get < n {
    acc.set(acc.get + acc.get)
  }
  acc.get
}

fn heuristic(n: Int) -> Int = 
  n * (n - 1) / 2

effect fn best_effort(n: Int) -> Int = 
  fan.min(compute.ms(1)) { 
    exact(n), 
    heuristic(n) 
  } 
  ?? -1
```

**Diagnostic:**

```
error: `in` does not start an expression: `let ... in <expr>` is OCaml/Haskell syntax
  --> /tmp/dojo-race-strategies-1.almd:4:19
  in let ... in
  here: let acc = ref 0 in
  hint: Almide has no `in`. Bindings are statements — one `let x = expr` per line inside a block `{ ... }` — and the block's last expression is its value. Delete the `in` and keep what follows it as the last line.
  try:
      {
          let x = 1
          let y = 2
          x + y
      }
  |
4 |   let acc = ref 0 in
  |                   ^^
error[E012]: duplicate function 'exact'
  at line 6
  in fn exact
  here: fn exact(n: Int) -> Int = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
  |
3 | fn exact(n: Int) -> Int =
  | -------------------------------- first definition of 'exact' here
...
6 | fn exact(n: Int) -> Int = {
  | ^
error[E003]: undefined variable 'ref'
  --> /tmp/dojo-race-strategies-1.almd:7:13
  in variable ref
  here: let acc = ref 0
  hint: Check the variable name
  |
7 |   let acc = ref 0
  |             ^^^
error[E025]: cannot infer a concrete type for this expression (type ?2)
  --> /tmp/dojo-race-strategies-1.almd:9:5
  in this expression with an unconstrained type
  here: acc.set(acc.get + acc.get)
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: Int = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
  |
9 |     acc.set(acc.get + acc.get)
  |     ^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E042]: this statement discards a value of type `Int` — the statement does nothing
  --> /tmp/dojo-race-strategies-1.almd:7:17
  in unused value
  here: let acc = ref 0
  hint: Nothing reads this `Int`, and the call is not declared `effect` and takes no `mut` parameter, so the statement does nothing. Use the value (a copy function returns the new value: `m = map.set(m, k, v)`), or discard it on purpose with `let _ = expr` (ADR-0050).
  |
7 |   let acc = ref 0
  |                 ^

5 error(s) found
FAILED: /tmp/dojo-race-strategies-1.almd
  parse error: `in` does not start an expression: `let ... in <expr>` is OCaml/Haskell syntax
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-race-strategies-1.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 3 (FAIL)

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

fn heuristic(n: Int) -> Int = 
  n * (n - 1) / 2

effect fn best_effort(n: Int) -> Int = 
  fan.race(compute.ms(1)) { 
    exact(n), 
    heuristic(n) 
  } 
  ?? -1
```

**Diagnostic:**

```
error[E027]: fan.race was renamed to fan.min, and the clock argument is required
  --> /tmp/dojo-race-strategies-2.almd:15:3
  in fan.race
  here: fan.race(compute.ms(1)) {
  hint: `fan.min(compute.ms(5)) { a(), b() }` picks the branch that spends the LEAST deterministic computation within the budget (ties go to source order); a dynamic list is `fan.min(compute.ms(5), xs, (x) => ok(f(x)))`. The clock says what "least" is measured on. For the first candidate that SUCCEEDS in source order, write `a() ?? b()`.
   |
15 |   fan.race(compute.ms(1)) {
   |   ^^^
error[E009]: cannot reassign immutable binding 'acc'
  --> /tmp/dojo-race-strategies-2.almd:5:17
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
  --> /tmp/dojo-race-strategies-2.almd:6:13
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

3 error(s) found
FAILED: /tmp/dojo-race-strategies-2.almd
  parse error: fan.race was renamed to fan.min, and the clock argument is required
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-race-strategies-2.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 4 (PASS)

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

fn heuristic(n: Int) -> Int = 
  n * (n - 1) / 2

effect fn best_effort(n: Int) -> Int = 
  fan.min(compute.ms(1)) { 
    exact(n), 
    heuristic(n) 
  } 
  ?? -1
```
