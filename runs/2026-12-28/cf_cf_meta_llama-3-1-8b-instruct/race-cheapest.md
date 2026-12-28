# race-cheapest

- **model**: `cf:@cf/meta/llama-3.1-8b-instruct`
- **state**: `measured`
- **success**: yes
- **retries**: 3
- **category**: pass-retry

## Attempts

### Attempt 1 (FAIL)

```almide
fn cheapest_probe(costs: List[Int]) -> Int = {
  fan.race(costs, (x) => {
    let result = probe(x)
    ok(result)
  }) ?? -1
}

fn probe(n: Int) -> Int = {
  var i = 0
  var acc = 0
  while i < n { acc = (acc + i * 7) % 999983; i = i + 1 }
  acc
}
```

**Diagnostic:**

```
error[E027]: fan.race was renamed to fan.min, and the clock argument is required
  --> /tmp/dojo-race-cheapest-0.almd:2:3
  in fan.race
  here: fan.race(costs, (x) => {
  hint: `fan.min(compute.ms(5)) { a(), b() }` picks the branch that spends the LEAST deterministic computation within the budget (ties go to source order); a dynamic list is `fan.min(compute.ms(5), xs, (x) => ok(f(x)))`. The clock says what "least" is measured on. For the first candidate that SUCCEEDS in source order, write `a() ?? b()`.
  |
2 |   fan.race(costs, (x) => {
  |   ^^^
error[E001]: type mismatch in call to assert_eq(): expected Int but got Result[Int, ?16]
  --> /tmp/dojo-race-cheapest-0.almd:17:19
  in call to assert_eq()
  here: assert_eq(r, ok(313950))
  hint: Fix the expression type or change the expected type
   |
17 |   assert_eq(r, ok(313950))
   |                   ^^^^^^
error[E001]: type mismatch in call to assert_eq(): expected Int but got Result[Int, ?19]
  --> /tmp/dojo-race-cheapest-0.almd:21:19
  in call to assert_eq()
  here: assert_eq(r, ok(315))
  hint: Fix the expression type or change the expected type
   |
21 |   assert_eq(r, ok(315))
   |                   ^^^
error[E001]: type mismatch in call to assert_eq(): expected Int but got Result[Int, ?22]
  --> /tmp/dojo-race-cheapest-0.almd:25:20
  in call to assert_eq()
  here: assert_eq(r, ok(-1))
  hint: Fix the expression type or change the expected type
   |
25 |   assert_eq(r, ok(-1))
   |                    ^

4 error(s) found
FAILED: /tmp/dojo-race-cheapest-0.almd
  parse error: fan.race was renamed to fan.min, and the clock argument is required
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-race-cheapest-0.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (FAIL)

```almide
fn cheapest_probe(costs: List[Int]) -> Int = {
  fan.min(compute.ms(5), costs, (x) => {
    let result = probe(x)
    ok(result)
  }) ?? -1
}

fn probe(n: Int) -> Int = {
  var i = 0
  var acc = 0
  while i < n { acc = (acc + i * 7) % 999983; i = i + 1 }
  acc
}
```

**Diagnostic:**

```
error[E007]: fan.min can only be used inside an effect fn
  --> /tmp/dojo-race-cheapest-1.almd:2:3
  in fan.min
  here: fan.min(compute.ms(5), costs, (x) => {
  hint: Mark the enclosing function as `effect fn`
  |
2 |   fan.min(compute.ms(5), costs, (x) => {
  |   ^^^
error[E001]: type mismatch in call to assert_eq(): expected Int but got Result[Int, ?17]
  --> /tmp/dojo-race-cheapest-1.almd:17:19
  in call to assert_eq()
  here: assert_eq(r, ok(313950))
  hint: Fix the expression type or change the expected type
   |
17 |   assert_eq(r, ok(313950))
   |                   ^^^^^^
error[E001]: type mismatch in call to assert_eq(): expected Int but got Result[Int, ?20]
  --> /tmp/dojo-race-cheapest-1.almd:21:19
  in call to assert_eq()
  here: assert_eq(r, ok(315))
  hint: Fix the expression type or change the expected type
   |
21 |   assert_eq(r, ok(315))
   |                   ^^^
error[E001]: type mismatch in call to assert_eq(): expected Int but got Result[Int, ?23]
  --> /tmp/dojo-race-cheapest-1.almd:25:20
  in call to assert_eq()
  here: assert_eq(r, ok(-1))
  hint: Fix the expression type or change the expected type
   |
25 |   assert_eq(r, ok(-1))
   |                    ^

4 error(s) found
FAILED: /tmp/dojo-race-cheapest-1.almd
Compile error for /tmp/dojo-race-cheapest-1.almd:
compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 3 (FAIL)

```almide
effect fn cheapest_probe(costs: List[Int]) -> Int = {
  fan.race(costs, (x) => {
    let result = probe(x)
    ok(result)
  }) ?? -1
}

fn probe(n: Int) -> Int = {
  var i = 0
  var acc = 0
  while i < n { acc = (acc + i * 7) % 999983; i = i + 1 }
  acc
}
```

**Diagnostic:**

```
error[E027]: fan.race was renamed to fan.min, and the clock argument is required
  --> /tmp/dojo-race-cheapest-2.almd:2:3
  in fan.race
  here: fan.race(costs, (x) => {
  hint: `fan.min(compute.ms(5)) { a(), b() }` picks the branch that spends the LEAST deterministic computation within the budget (ties go to source order); a dynamic list is `fan.min(compute.ms(5), xs, (x) => ok(f(x)))`. The clock says what "least" is measured on. For the first candidate that SUCCEEDS in source order, write `a() ?? b()`.
  |
2 |   fan.race(costs, (x) => {
  |   ^^^

1 error(s) found
FAILED: /tmp/dojo-race-cheapest-2.almd
  parse error: fan.race was renamed to fan.min, and the clock argument is required
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-race-cheapest-2.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 4 (PASS)

```almide
effect fn cheapest_probe(costs: List[Int]) -> Int = {
  fan.min(compute.ms(5), costs, (x) => {
    let result = probe(x)
    ok(result)
  }) ?? -1
}

fn probe(n: Int) -> Int = {
  var i = 0
  var acc = 0
  while i < n { acc = (acc + i * 7) % 999983; i = i + 1 }
  acc
}
```
