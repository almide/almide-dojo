# bounded-total

- **model**: `cf:@cf/meta/llama-3.1-8b-instruct`
- **state**: `measured`
- **success**: no
- **retries**: 3
- **category**: parse-error

## Attempts

### Attempt 1 (FAIL)

```almide
fn safe_total(xs: List[Int]) -> Int = {
  fn sum(xs: List[Int]) -> Int = {
    match xs {
      some(x :: xs) => x + sum(xs)
      none => 0
    }
  }
  fan.bounded(compute.ms(100)) {
    sum(xs)
  } ?? -1
}
```

**Diagnostic:**

```
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-0.almd:2:3
  in nested fn
  here: fn sum(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
  |
2 |   fn sum(xs: List[Int]) -> Int = {
  |   ^^
error: Expected RParen at line 4:14 (got Colon ':')
  --> /tmp/dojo-bounded-total-0.almd:4:14
  here: some(x :: xs) => x + sum(xs)
  hint: Missing ')'. Check for an unclosed '(' earlier in this expression
  |
4 |       some(x :: xs) => x + sum(xs)
  |              ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 8:3 (got Fan 'fan')
  --> /tmp/dojo-bounded-total-0.almd:8:3
  here: fan.bounded(compute.ms(100)) {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
  |
8 |   fan.bounded(compute.ms(100)) {
  |   ^
error[E001]: type mismatch in call to assert_eq(): expected Int but got Result[Int, ?4]
  --> /tmp/dojo-bounded-total-0.almd:15:19
  in call to assert_eq()
  here: assert_eq(r, ok(6))
  hint: Fix the expression type or change the expected type
   |
15 |   assert_eq(r, ok(6))
   |                   ^
error[E001]: type mismatch in call to assert_eq(): expected Int but got Result[Int, ?7]
  --> /tmp/dojo-bounded-total-0.almd:19:19
  in call to assert_eq()
  here: assert_eq(r, ok(0))
  hint: Fix the expression type or change the expected type
   |
19 |   assert_eq(r, ok(0))
   |                   ^
error[E001]: type mismatch in call to assert_eq(): expected Int but got Result[Int, ?12]
  --> /tmp/dojo-bounded-total-0.almd:23:19
  in call to assert_eq()
  here: assert_eq(r, ok(0))
  hint: Fix the expression type or change the expected type
   |
23 |   assert_eq(r, ok(0))
   |                   ^

6 error(s) found
FAILED: /tmp/dojo-bounded-total-0.almd
  parse error: `fn` cannot be declared inside a function body
  parse error: Expected RParen at line 4:14 (got Colon ':')
  parse error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 8:3 (got Fan 'fan')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-bounded-total-0.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (FAIL)

```almide
fn safe_total(xs: List[Int]) -> Int = {
  fn sum(xs: List[Int]) -> Result[Int, ?] = {
    match xs {
      some(x :: xs) => {
        let r = sum(xs)
        match r {
          ok(total) => ok(x + total)
          err(_) => err(?)
        }
      }
      none => ok(0)
    }
  }
  fan.bounded(compute.ms(100)) {
    sum(xs)
  } ?? -1
}
```

**Diagnostic:**

```
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-1.almd:2:3
  in nested fn
  here: fn sum(xs: List[Int]) -> Result[Int, ?] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
  |
2 |   fn sum(xs: List[Int]) -> Result[Int, ?] = {
  |   ^^
error: Expected RParen at line 4:14 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:4:14
  here: some(x :: xs) => {
  hint: Missing ')'. Check for an unclosed '(' earlier in this expression
  |
4 |       some(x :: xs) => {
  |              ^
error: Expected expression at line 8:25 (got Question '?')
  --> /tmp/dojo-bounded-total-1.almd:8:25
  here: err(_) => err(?)
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
  |
8 |           err(_) => err(?)
  |                         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 10:7 (got RBrace '}')
  --> /tmp/dojo-bounded-total-1.almd:10:7
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
10 |       }
   |       ^
error[E001]: type mismatch in call to assert_eq(): expected Int but got Result[Int, ?4]
  --> /tmp/dojo-bounded-total-1.almd:21:19
  in call to assert_eq()
  here: assert_eq(r, ok(6))
  hint: Fix the expression type or change the expected type
   |
21 |   assert_eq(r, ok(6))
   |                   ^
error[E001]: type mismatch in call to assert_eq(): expected Int but got Result[Int, ?7]
  --> /tmp/dojo-bounded-total-1.almd:25:19
  in call to assert_eq()
  here: assert_eq(r, ok(0))
  hint: Fix the expression type or change the expected type
   |
25 |   assert_eq(r, ok(0))
   |                   ^
error[E001]: type mismatch in call to assert_eq(): expected Int but got Result[Int, ?12]
  --> /tmp/dojo-bounded-total-1.almd:29:19
  in call to assert_eq()
  here: assert_eq(r, ok(0))
  hint: Fix the expression type or change the expected type
   |
29 |   assert_eq(r, ok(0))
   |                   ^

7 error(s) found
FAILED: /tmp/dojo-bounded-total-1.almd
  parse error: `fn` cannot be declared inside a function body
  parse error: Expected RParen at line 4:14 (got Colon ':')
  parse error: Expected expression at line 8:25 (got Question '?')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-bounded-total-1.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 3 (FAIL)

```almide
fn safe_total(xs: List[Int]) -> Int = {
  fn sum(xs: List[Int]) -> Int = {
    match xs {
      some(x :: xs) => x + sum(xs)
      none => 0
    }
  }
  fan.bounded(compute.ms(100)) {
    sum(xs)
  } ?? -1
}
```

**Diagnostic:**

```
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-2.almd:2:3
  in nested fn
  here: fn sum(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
  |
2 |   fn sum(xs: List[Int]) -> Int = {
  |   ^^
error: Expected RParen at line 4:14 (got Colon ':')
  --> /tmp/dojo-bounded-total-2.almd:4:14
  here: some(x :: xs) => x + sum(xs)
  hint: Missing ')'. Check for an unclosed '(' earlier in this expression
  |
4 |       some(x :: xs) => x + sum(xs)
  |              ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 8:3 (got Fan 'fan')
  --> /tmp/dojo-bounded-total-2.almd:8:3
  here: fan.bounded(compute.ms(100)) {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
  |
8 |   fan.bounded(compute.ms(100)) {
  |   ^
error[E001]: type mismatch in call to assert_eq(): expected Int but got Result[Int, ?4]
  --> /tmp/dojo-bounded-total-2.almd:15:19
  in call to assert_eq()
  here: assert_eq(r, ok(6))
  hint: Fix the expression type or change the expected type
   |
15 |   assert_eq(r, ok(6))
   |                   ^
error[E001]: type mismatch in call to assert_eq(): expected Int but got Result[Int, ?7]
  --> /tmp/dojo-bounded-total-2.almd:19:19
  in call to assert_eq()
  here: assert_eq(r, ok(0))
  hint: Fix the expression type or change the expected type
   |
19 |   assert_eq(r, ok(0))
   |                   ^
error[E001]: type mismatch in call to assert_eq(): expected Int but got Result[Int, ?12]
  --> /tmp/dojo-bounded-total-2.almd:23:19
  in call to assert_eq()
  here: assert_eq(r, ok(0))
  hint: Fix the expression type or change the expected type
   |
23 |   assert_eq(r, ok(0))
   |                   ^

6 error(s) found
FAILED: /tmp/dojo-bounded-total-2.almd
  parse error: `fn` cannot be declared inside a function body
  parse error: Expected RParen at line 4:14 (got Colon ':')
  parse error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 8:3 (got Fan 'fan')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-bounded-total-2.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 4 (FAIL)

```almide
fn safe_total(xs: List[Int]) -> Int = {
  fn sum(xs: List[Int]) -> Result[Int, ?] = {
    match xs {
      some(x :: xs) => {
        let r = sum(xs)
        match r {
          ok(total) => ok(x + total)
          err(_) => err(?)
        }
      }
      none => ok(0)
    }
  }
  fan.bounded(compute.ms(100)) {
    sum(xs)
  } ?? -1
}
```

**Diagnostic:**

```
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:2:3
  in nested fn
  here: fn sum(xs: List[Int]) -> Result[Int, ?] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
  |
2 |   fn sum(xs: List[Int]) -> Result[Int, ?] = {
  |   ^^
error: Expected RParen at line 4:14 (got Colon ':')
  --> /tmp/dojo-bounded-total-3.almd:4:14
  here: some(x :: xs) => {
  hint: Missing ')'. Check for an unclosed '(' earlier in this expression
  |
4 |       some(x :: xs) => {
  |              ^
error: Expected expression at line 8:25 (got Question '?')
  --> /tmp/dojo-bounded-total-3.almd:8:25
  here: err(_) => err(?)
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
  |
8 |           err(_) => err(?)
  |                         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 10:7 (got RBrace '}')
  --> /tmp/dojo-bounded-total-3.almd:10:7
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
10 |       }
   |       ^
error[E001]: type mismatch in call to assert_eq(): expected Int but got Result[Int, ?4]
  --> /tmp/dojo-bounded-total-3.almd:21:19
  in call to assert_eq()
  here: assert_eq(r, ok(6))
  hint: Fix the expression type or change the expected type
   |
21 |   assert_eq(r, ok(6))
   |                   ^
error[E001]: type mismatch in call to assert_eq(): expected Int but got Result[Int, ?7]
  --> /tmp/dojo-bounded-total-3.almd:25:19
  in call to assert_eq()
  here: assert_eq(r, ok(0))
  hint: Fix the expression type or change the expected type
   |
25 |   assert_eq(r, ok(0))
   |                   ^
error[E001]: type mismatch in call to assert_eq(): expected Int but got Result[Int, ?12]
  --> /tmp/dojo-bounded-total-3.almd:29:19
  in call to assert_eq()
  here: assert_eq(r, ok(0))
  hint: Fix the expression type or change the expected type
   |
29 |   assert_eq(r, ok(0))
   |                   ^

7 error(s) found
FAILED: /tmp/dojo-bounded-total-3.almd
  parse error: `fn` cannot be declared inside a function body
  parse error: Expected RParen at line 4:14 (got Colon ':')
  parse error: Expected expression at line 8:25 (got Question '?')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-bounded-total-3.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
