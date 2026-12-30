# race-strategies

- **model**: `cf:@cf/meta/llama-3.3-70b-instruct-fp8-fast`
- **state**: `measured`
- **success**: no
- **retries**: 3
- **category**: compile-error
- **diagnostic code**: `E034`

## Attempts

### Attempt 1 (FAIL)

```almide
import fan

fn exact(n: Int) -> Int = 
  let acc = ref 0 in
  while acc.get() < n do
    acc.set(acc.get() + acc.get())
  acc.get()

fn heuristic(n: Int) -> Int = 
  n * (n - 1) / 2

effect fn best_effort(n: Int) -> Int = 
  fan.race(compute.ms(1)) { exact(n); heuristic(n) } ?? -1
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
  --> /tmp/dojo-race-strategies-0.almd:5:23
  in while body
  here: while acc.get() < n do
  hint: Almide uses `while cond { ... }` (curly braces). But `while` requires a `var` accumulator — pure/effect fns usually want recursion instead.
  try:
      // Almide `while` needs braces (not `do ... done`):
      var i = 0
      while cond(i) { i = i + 1 }
      
      // For pure fn, prefer recursion over `var` + while:
      fn loop(i: Int, acc: T) -> T =
      if !cond(i) then acc else loop(i + 1, next(acc, i))
  |
5 |   while acc.get() < n do
  |                       ^^
error[E027]: fan.race was renamed to fan.min, and the clock argument is required
  --> /tmp/dojo-race-strategies-0.almd:13:3
  in fan.race
  here: fan.race(compute.ms(1)) { exact(n); heuristic(n) } ?? -1
  hint: `fan.min(compute.ms(5)) { a(), b() }` picks the branch that spends the LEAST deterministic computation within the budget (ties go to source order); a dynamic list is `fan.min(compute.ms(5), xs, (x) => ok(f(x)))`. The clock says what "least" is measured on. For the first candidate that SUCCEEDS in source order, write `a() ?? b()`.
   |
13 |   fan.race(compute.ms(1)) { exact(n); heuristic(n) } ?? -1
   |   ^^^
error: fan.race arms are separated by `,` or a newline, not `;`, at line 13:37
  --> /tmp/dojo-race-strategies-0.almd:13:37
  here: fan.race(compute.ms(1)) { exact(n); heuristic(n) } ?? -1
  hint: arms run as parallel siblings — `;` is the sequencing separator and stays legal only INSIDE a block arm: { let x = f(); g(x) }
   |
13 |   fan.race(compute.ms(1)) { exact(n); heuristic(n) } ?? -1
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
  {
    while acc.get() < n {
      acc.set(acc.get() + 1)
    }
    acc.get()
  }

fn heuristic(n: Int) -> Int = 
  n * (n - 1) / 2

effect fn best_effort(n: Int) -> Int = 
  fan.min(compute.ms(1)) 
  { 
    exact(n) 
  }, 
  { 
    heuristic(n) 
  } ?? -1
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
error: this indented line is not part of `fn exact`: a body without braces is a single expression
  --> /tmp/dojo-race-strategies-1.almd:10:3
  in fn body
  here: }
  hint: `fn exact` ends after its first expression (line 9), so line 10 is read as a new top-level declaration. To run several statements, wrap the body in braces:
  try:
      fn exact(n: Int) -> Int = {
        let acc = ref 0 in
        {
          while acc.get() < n {
            acc.set(acc.get() + 1)
          }
          acc.get()
        }
      }
   |
 3 | fn exact(n: Int) -> Int =
   | ------------- declared here
...
10 |   }
   |   ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 19:4 (got Comma ',')
  --> /tmp/dojo-race-strategies-1.almd:19:4
  here: },
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
19 |   },
   |    ^
error[E041]: implicit propagation of this fn's tail value was removed — this value is a Result (ADR-0008)
  --> /tmp/dojo-race-strategies-1.almd:16:3
  in implicit propagation
  here: fan.min(compute.ms(1))
  hint: The auto-? of the 0.54 deprecation window (E041) is gone: a fallible call yields a Result VALUE in every position. Write `expr!` to propagate, or consume the Result as a value (`??`, `?`, match ok/err).
   |
16 |   fan.min(compute.ms(1))
   |   ^^^

4 error(s) found
FAILED: /tmp/dojo-race-strategies-1.almd
  parse error: `in` does not start an expression: `let ... in <expr>` is OCaml/Haskell syntax
  parse error: this indented line is not part of `fn exact`: a body without braces is a single expression
  parse error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 19:4 (got Comma ',')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-race-strategies-1.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 3 (FAIL)

```almide
import fan

fn exact(n: Int) -> Int = 
  let acc = ref 0 in
  {
    while acc.get() < n do {
      acc.set(acc.get() + 1)
    }
    acc.get()
  }

fn heuristic(n: Int) -> Int = 
  n * (n - 1) / 2

effect fn best_effort(n: Int) -> Int = 
  fan.race(compute.ms(1)) { exact(n) } ?? fan.race(compute.ms(1)) { heuristic(n) } ?? -1
```

**Diagnostic:**

```
error: `in` does not start an expression: `let ... in <expr>` is OCaml/Haskell syntax
  --> /tmp/dojo-race-strategies-2.almd:4:19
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
  --> /tmp/dojo-race-strategies-2.almd:6:25
  in while body
  here: while acc.get() < n do {
  hint: Almide uses `while cond { ... }` (curly braces). But `while` requires a `var` accumulator — pure/effect fns usually want recursion instead.
  try:
      // Almide `while` needs braces (not `do ... done`):
      var i = 0
      while cond(i) { i = i + 1 }
      
      // For pure fn, prefer recursion over `var` + while:
      fn loop(i: Int, acc: T) -> T =
      if !cond(i) then acc else loop(i + 1, next(acc, i))
  |
6 |     while acc.get() < n do {
  |                         ^^
error: this indented line is not part of `fn exact`: a body without braces is a single expression
  --> /tmp/dojo-race-strategies-2.almd:8:5
  in fn body
  here: }
  hint: `fn exact` ends after its first expression (line 7), so line 8 is read as a new top-level declaration. To run several statements, wrap the body in braces:
  try:
      fn exact(n: Int) -> Int = {
        let acc = ref 0 in
        {
          while acc.get() < n do {
            acc.set(acc.get() + 1)
          }
          acc.get()
        }
      }
  |
3 | fn exact(n: Int) -> Int =
  | ------------- declared here
...
8 |     }
  |     ^
error[E027]: fan.race was renamed to fan.min, and the clock argument is required
  --> /tmp/dojo-race-strategies-2.almd:16:3
  in fan.race
  here: fan.race(compute.ms(1)) { exact(n) } ?? fan.race(compute.ms(1)) { heuristic(n) } ?? -1
  hint: `fan.min(compute.ms(5)) { a(), b() }` picks the branch that spends the LEAST deterministic computation within the budget (ties go to source order); a dynamic list is `fan.min(compute.ms(5), xs, (x) => ok(f(x)))`. The clock says what "least" is measured on. For the first candidate that SUCCEEDS in source order, write `a() ?? b()`.
   |
16 |   fan.race(compute.ms(1)) { exact(n) } ?? fan.race(compute.ms(1)) { heuristic(n) } ?? -1
   |   ^^^
error[E027]: fan.race was renamed to fan.min, and the clock argument is required
  --> /tmp/dojo-race-strategies-2.almd:16:43
  in fan.race
  here: fan.race(compute.ms(1)) { exact(n) } ?? fan.race(compute.ms(1)) { heuristic(n) } ?? -1
  hint: `fan.min(compute.ms(5)) { a(), b() }` picks the branch that spends the LEAST deterministic computation within the budget (ties go to source order); a dynamic list is `fan.min(compute.ms(5), xs, (x) => ok(f(x)))`. The clock says what "least" is measured on. For the first candidate that SUCCEEDS in source order, write `a() ?? b()`.
   |
16 |   fan.race(compute.ms(1)) { exact(n) } ?? fan.race(compute.ms(1)) { heuristic(n) } ?? -1
   |                                           ^^^

5 error(s) found
FAILED: /tmp/dojo-race-strategies-2.almd
  parse error: `in` does not start an expression: `let ... in <expr>` is OCaml/Haskell syntax
  parse error: `while ... do ... done` is Pascal/Ruby syntax
  parse error: this indented line is not part of `fn exact`: a body without braces is a single expression
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-race-strategies-2.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 4 (FAIL)

```almide
fn exact(n: Int) -> Int = 
  let acc = ref 0 in
  {
    var i = 0
    while i < n {
      acc.set(acc.get() + i)
      i = i + 1
    }
    acc.get()
  }

fn heuristic(n: Int) -> Int = 
  n * (n - 1) / 2

effect fn best_effort(n: Int) -> Int = 
  exact(n) ?? heuristic(n) ?? -1
```

**Diagnostic:**

```
error: `in` does not start an expression: `let ... in <expr>` is OCaml/Haskell syntax
  --> /tmp/dojo-race-strategies-3.almd:2:19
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
2 |   let acc = ref 0 in
  |                   ^^
error: this indented line is not part of `fn exact`: a body without braces is a single expression
  --> /tmp/dojo-race-strategies-3.almd:10:3
  in fn body
  here: }
  hint: `fn exact` ends after its first expression (line 9), so line 10 is read as a new top-level declaration. To run several statements, wrap the body in braces:
  try:
      fn exact(n: Int) -> Int = {
        let acc = ref 0 in
        {
          var i = 0
          while i < n {
            acc.set(acc.get() + i)
            i = i + 1
          }
          acc.get()
        }
      }
   |
 1 | fn exact(n: Int) -> Int =
   | ------------- declared here
...
10 |   }
   |   ^
error[E034]: operator '??' requires Option or Result type but got Int
  --> /tmp/dojo-race-strategies-3.almd:16:32
  in operator ??
  here: exact(n) ?? heuristic(n) ?? -1
  hint: Use '??' only on Option[T] or Result[T, E] values
   |
16 |   exact(n) ?? heuristic(n) ?? -1
   |                                ^
error[E034]: operator '??' requires Option or Result type but got Int
  --> /tmp/dojo-race-strategies-3.almd:16:32
  in operator ??
  here: exact(n) ?? heuristic(n) ?? -1
  hint: Use '??' only on Option[T] or Result[T, E] values
   |
16 |   exact(n) ?? heuristic(n) ?? -1
   |                                ^

4 error(s) found
FAILED: /tmp/dojo-race-strategies-3.almd
  parse error: `in` does not start an expression: `let ... in <expr>` is OCaml/Haskell syntax
  parse error: this indented line is not part of `fn exact`: a body without braces is a single expression
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-race-strategies-3.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
