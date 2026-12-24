# bounded-total

- **model**: `cf:@cf/meta/llama-3.1-8b-instruct`
- **state**: `measured`
- **success**: no
- **retries**: 3
- **category**: parse-error

## Attempts

### Attempt 1 (FAIL)

```almide
effect fn safe_total(xs: List[Int]) -> Int = {
  fn sum(xs: List[Int], i: Int) -> Int = {
    if list.is_empty(xs) then 0
    else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
  }
  fan.bounded(compute.ms(100)) {
    sum(xs, 0)
  } ?? -1
}
```

**Diagnostic:**

```
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-0.almd:2:3
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
  |
2 |   fn sum(xs: List[Int], i: Int) -> Int = {
  |   ^^

1 error(s) found
FAILED: /tmp/dojo-bounded-total-0.almd
  parse error: `fn` cannot be declared inside a function body
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-bounded-total-0.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (FAIL)

```almide
effect fn safe_total(xs: List[Int]) -> Int = {
  fn sum(xs: List[Int], i: Int) -> Int = {
    if list.is_empty(xs) then 0
    else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
  }
  fan.bounded(compute.ms(100)) {
    sum(xs, 0)
  } ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  fan.bounded(compute.ms(100)) {
    fn sum(xs: List[Int], i: Int) -> Int = {
      if list.is_empty(xs) then 0
      else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
    }
    sum(xs, 0)
  } ?? -1
```

**Diagnostic:**

```
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-1.almd:2:3
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
  |
2 |   fn sum(xs: List[Int], i: Int) -> Int = {
  |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-1.almd:13:5
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
   |
13 |     fn sum(xs: List[Int], i: Int) -> Int = {
   |     ^^
error: Expected expression at line 20:1 (got Test 'test')
  --> /tmp/dojo-bounded-total-1.almd:20:1
  here: test "bounded total small" {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
20 | test "bounded total small" {
   | ^

3 error(s) found
FAILED: /tmp/dojo-bounded-total-1.almd
  parse error: `fn` cannot be declared inside a function body
  parse error: `fn` cannot be declared inside a function body
  parse error: Expected expression at line 20:1 (got Test 'test')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-bounded-total-1.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 3 (FAIL)

```almide
effect fn safe_total(xs: List[Int]) -> Int = {
  fn sum(xs: List[Int], i: Int) -> Int = {
    if list.is_empty(xs) then 0
    else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
  }
  fan.bounded(compute.ms(100)) {
    sum(xs, 0)
  } ?? -1

effect fn safe_total(xs: List[Int]) -> Int = {
  fan.bounded(compute.ms(100)) {
    fn sum(xs: List[Int], i: Int) -> Int = {
      if list.is_empty(xs) then 0
      else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
    }
    sum(xs, 0)
  } ?? -1
```

**Diagnostic:**

```
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-2.almd:2:3
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
  |
2 |   fn sum(xs: List[Int], i: Int) -> Int = {
  |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-2.almd:10:1
  in nested fn
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
   |
10 | effect fn safe_total(xs: List[Int]) -> Int = {
   | ^^^^^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-2.almd:12:5
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
   |
12 |     fn sum(xs: List[Int], i: Int) -> Int = {
   |     ^^
error: Expected expression at line 19:1 (got Test 'test')
  --> /tmp/dojo-bounded-total-2.almd:19:1
  here: test "bounded total small" {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
19 | test "bounded total small" {
   | ^
error: Expected expression at line 23:1 (got Test 'test')
  --> /tmp/dojo-bounded-total-2.almd:23:1
  here: test "bounded total empty" {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
23 | test "bounded total empty" {
   | ^

5 error(s) found
FAILED: /tmp/dojo-bounded-total-2.almd
  parse error: `fn` cannot be declared inside a function body
  parse error: `fn` cannot be declared inside a function body
  parse error: `fn` cannot be declared inside a function body
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-bounded-total-2.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 4 (FAIL)

```almide
effect fn safe_total(xs: List[Int]) -> Int = {
  fn sum(xs: List[Int], i: Int) -> Int = {
    if list.is_empty(xs) then 0
    else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
  }
  fan.bounded(compute.ms(100)) {
    sum(xs, 0)
  } ?? -1

effect fn safe_total(xs: List[Int]) -> Int = {
  fan.bounded(compute.ms(100)) {
    fn sum(xs: List[Int], i: Int) -> Int = {
      if list.is_empty(xs) then 0
      else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
    }
    sum(xs, 0)
  } ?? -1

effect fn safe_total(xs: List[Int]) -> Int = {
  fn sum(xs: List[Int], i: Int) -> Int = {
    if list.is_empty(xs) then 0
    else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
  }
  fan.bounded(compute.ms(100)) {
    sum(xs, 0)
  } ?? -1

effect fn safe_total(xs: List[Int]) -> Int = {
  fan.bounded(compute.ms(100)) {
    fn sum(xs: List[Int], i: Int) -> Int = {
      if list.is_empty(xs) then 0
      else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
    }
    sum(xs, 0)
  } ?? -1

effect fn safe_total(xs: List[Int]) -> Int = {
  fn sum(xs: List[Int], i: Int) -> Int = {
    if list.is_empty(xs) then 0
    else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
  }
  fan.bounded(compute.ms(100)) {
    sum(xs, 0)
  } ?? -1

effect fn safe_total(xs: List[Int]) -> Int = {
  fan.bounded(compute.ms(100)) {
    fn sum(xs: List[Int], i: Int) -> Int = {
      if list.is_empty(xs) then 0
      else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
    }
    sum(xs, 0)
  } ?? -1

effect fn safe_total(xs: List[Int]) -> Int = {
  fn sum(xs: List[Int], i: Int) -> Int = {
    if list.is_empty(xs) then 0
    else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
  }
  fan.bounded(compute.ms(100)) {
    sum(xs, 0)
  } ?? -1

effect fn safe_total(xs: List[Int]) -> Int = {
  fan.bounded(compute.ms(100)) {
    fn sum(xs: List[Int], i: Int) -> Int = {
      if list.is_empty(xs) then 0
      else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
    }
    sum(xs, 0)
  } ?? -1

effect fn safe_total(xs: List[Int]) -> Int = {
  fn sum(xs: List[Int], i: Int) -> Int = {
    if list.is_empty(xs) then 0
    else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
  }
  fan.bounded(compute.ms(100)) {
    sum(xs, 0)
  } ?? -1

effect fn safe_total(xs: List[Int]) -> Int = {
  fan.bounded(compute.ms(100)) {
    fn sum(xs: List[Int], i: Int) -> Int = {
      if list.is_empty(xs) then 0
      else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
    }
    sum(xs, 0)
  } ?? -1

effect fn safe_total(xs: List[Int]) -> Int = {
  fn sum(xs: List[Int], i: Int) -> Int = {
    if list.is_empty(xs) then 0
    else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
  }
  fan.bounded(compute.ms(100)) {
    sum(xs, 0)
  } ?? -1

effect fn safe_total(xs: List[Int]) -> Int = {
  fan.bounded(compute.ms(100)) {
    fn sum(xs: List[Int], i: Int) -> Int = {
      if list.is_empty(xs) then 0
      else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
    }
    sum(xs, 0)
  } ?? -1

effect fn safe_total(xs: List[Int]) -> Int = {
  fn sum(xs: List[Int], i: Int) -> Int = {
    if list.is_empty(xs) then 0
    else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
  }
  fan.bounded(compute.ms(100)) {
    sum(xs, 0)
  } ?? -1

effect fn safe_total(xs: List[Int]) -> Int = {
  fan.bounded(compute.ms(100)) {
    fn sum(xs: List[Int], i: Int) -> Int = {
      if list.is_empty(xs) then 0
      else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
    }
    sum(xs, 0)
  } ?? -1

effect fn safe_total(xs: List[Int]) -> Int = {
  fn sum(xs: List[Int], i: Int) -> Int = {
    if list.is_empty(xs) then 0
    else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
  }
  fan.bounded(compute.ms(100)) {
    sum(xs, 0)
  } ?? -1

effect fn safe_total(xs: List[Int]) -> Int = {
  fan.bounded(compute.ms(100)) {
    fn sum(xs: List[Int], i: Int) -> Int = {
      if list.is_empty(xs) then 0
      else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
    }
    sum(xs, 0)
  } ?? -1

effect fn safe_total(xs: List[Int]) -> Int = {
  fn sum(xs: List[Int], i: Int) -> Int = {
    if list.is_empty(xs) then 0
    else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
  }
  fan.bounded(compute.ms(100)) {
    sum(xs, 0)
  } ?? -1

effect fn safe_total(xs: List[Int]) -> Int = {
  fan.bounded(compute.ms(100)) {
    fn sum(xs: List[Int], i: Int) -> Int = {
      if list.is_empty(xs) then 0
      else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
    }
    sum(xs, 0)
  } ?? -1

effect fn safe_total(xs: List[Int]) -> Int = {
  fn sum(xs: List[Int], i: Int) -> Int = {
    if list.is_empty(xs) then 0
    else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
  }
  fan.bounded(compute.ms(100)) {
    sum(xs, 0)
  } ?? -1

effect fn safe_total(xs: List[Int]) -> Int = {
  fan.bounded(compute.ms(100)) {
    fn sum(xs: List[Int], i: Int) -> Int = {
      if list.is_empty(xs) then 0
      else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
    }
    sum(xs, 0)
  } ?? -1

effect fn safe_total(xs: List[Int]) -> Int = {
  fn sum(xs: List[Int], i: Int) -> Int = {
    if list.is_empty(xs) then 0
    else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
  }
  fan.bounded(compute.ms(100)) {
    sum(xs, 0)
  } ?? -1

effect fn safe_total(xs: List[Int]) -> Int = {
  fan.bounded(compute.ms(100)) {
    fn sum(xs: List[Int], i: Int) -> Int = {
      if list.is_empty(xs) then 0
      else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
    }
    sum(xs, 0)
  } ?? -1

effect fn safe_total(xs: List[Int]) -> Int = {
  fn sum(xs: List[Int], i: Int) -> Int = {
    if list.is_empty(xs) then 0
    else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
  }
  fan.bounded(compute.ms(100)) {
    sum(xs, 0)
  } ?? -1

effect fn safe_total(xs: List[Int]) -> Int = {
  fan.bounded(compute.ms(100)) {
    fn sum(xs: List[Int], i: Int) -> Int = {
      if list.is_empty(xs) then 0
      else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
    }
    sum(xs, 0)
  } ?? -1

effect fn safe_total(xs: List[Int]) -> Int = {
  fn sum(xs: List[Int], i: Int) -> Int = {
    if list.is_empty(xs) then 0
    else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
  }
  fan.bounded(compute.ms(100)) {
    sum(xs, 0)
  } ?? -1

effect fn safe_total(xs: List[Int]) -> Int = {
  fan.bounded(compute.ms(100)) {
    fn sum(xs: List[Int], i: Int) -> Int = {
      if list.is_empty(xs) then 0
      else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
    }
    sum(xs, 0)
  } ?? -1

effect fn safe_total(xs: List[Int]) -> Int = {
  fn sum(xs: List[Int], i: Int) -> Int = {
    if list.is_empty(xs) then 0
    else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
  }
  fan.bounded(compute.ms(100)) {
    sum(xs, 0)
  } ?? -1

effect fn safe_total(xs: List[Int]) -> Int = {
  fan.bounded(compute.ms(100)) {
    fn sum(xs: List[Int], i: Int) -> Int = {
      if list.is_empty(xs) then 0
      else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
    }
    sum(xs, 0)
  } ?? -1

effect fn safe_total(xs: List[Int]) -> Int = {
  fn sum(xs: List[Int], i: Int) -> Int = {
    if list.is_empty(xs) then 0
    else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
  }
  fan.bounded(compute.ms(100)) {
    sum(xs, 0)
  } ?? -1

effect fn safe_total(xs: List[Int]) -> Int = {
  fan.bounded(compute.ms(100)) {
    fn sum(xs: List[Int], i: Int) -> Int = {
      if list.is_empty(xs) then 0
      else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
    }
    sum(xs, 0)
  } ?? -1

effect fn safe_total(xs: List[Int]) -> Int = {
  fn sum(xs: List[Int], i: Int) -> Int = {
    if list.is_empty(xs) then 0
    else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
  }
  fan.bounded(compute.ms(100)) {
    sum(xs, 0)
  } ?? -1

effect fn safe_total(xs: List[Int]) -> Int = {
  fan.bounded(compute.ms(100)) {
    fn sum(xs: List[Int], i: Int) -> Int = {
      if list.is_empty(xs) then 0
      else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
    }
    sum(xs, 0)
  } ?? -1

effect fn safe_total(xs: List[Int]) -> Int = {
  fn sum(xs: List[Int], i: Int) -> Int = {
    if list.is_empty(xs) then 0
    else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
  }
  fan.bounded(compute.ms(100)) {
    sum(xs, 0)
  } ?? -1

effect fn safe_total(xs: List[Int]) -> Int = {
  fan.bounded(compute.ms(100)) {
    fn sum(xs: List[Int], i: Int) -> Int = {
      if list.is_empty(xs) then 0
      else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
    }
    sum(xs, 0)
  } ?? -1

effect fn safe_total(xs: List[Int]) -> Int = {
  fn sum(xs: List[Int], i: Int) -> Int = {
    if list.is_empty(xs) then 0
    else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
  }
  fan.bounded(compute.ms(100)) {
    sum(xs, 0)
  } ?? -1

effect fn safe_total(xs: List[Int]) -> Int = {
  fan.bounded(compute.ms(100)) {
    fn sum(xs: List[Int], i: Int) -> Int = {
      if list.is_empty(xs) then 0
      else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
    }
    sum(xs, 0)
  } ?? -1

effect fn safe_total(xs: List[Int]) -> Int = {
  fn sum(xs: List[Int], i: Int) -> Int = {
    if list.is_empty(xs) then 0
    else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
  }
  fan.bounded(compute.ms(100)) {
    sum(xs, 0)
  } ?? -1

effect fn safe_total(xs: List[Int]) -> Int = {
  fan.bounded(compute.ms(100)) {
    fn sum(xs: List[Int], i: Int) -> Int = {
      if list.is_empty(xs) then 0
      else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
    }
    sum(xs, 0)
  } ?? -1

effect fn safe_total(xs: List[Int]) -> Int = {
  fn sum(xs: List[Int], i: Int) -> Int = {
    if list.is_empty(xs) then 0
    else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
  }
  fan.bounded(compute.ms(100)) {
    sum(xs, 0)
  } ?? -1

effect fn safe_total(xs: List[Int]) -> Int = {
  fan.bounded(compute.ms(100)) {
    fn sum(xs: List[Int], i: Int) -> Int = {
      if list.is_empty(xs) then 0
      else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
    }
    sum(xs, 0)
  } ?? -1

effect fn safe_total(xs: List[Int]) -> Int = {
  fn sum(xs: List[Int], i: Int) -> Int = {
    if list.is_empty(xs) then 0
    else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
  }
  fan.bounded(compute.ms(100)) {
    sum(xs, 0)
  } ?? -1

effect fn safe_total(xs: List[Int]) -> Int = {
  fan.bounded(compute.ms(100)) {
    fn sum(xs: List[Int], i: Int) -> Int = {
      if list.is_empty(xs) then 0
      else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
    }
    sum(xs, 0)
  } ?? -1

effect fn safe_total(xs: List[Int]) -> Int = {
  fn sum(xs: List[Int], i: Int) -> Int = {
    if list.is_empty(xs) then 0
    else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
  }
  fan.bounded(compute.ms(100)) {
    sum(xs, 0)
  } ?? -1

effect fn safe_total(xs: List[Int]) -> Int = {
  fan.bounded(compute.ms(100)) {
    fn sum(xs: List[Int], i: Int) -> Int = {
      if list.is_empty(xs) then 0
      else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
    }
    sum(xs, 0)
  } ?? -1

effect fn safe_total(xs: List[Int]) -> Int = {
  fn sum(xs: List[Int], i: Int) -> Int = {
    if list.is_empty(xs) then 0
    else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
  }
  fan.bounded(compute.ms(100)) {
    sum(xs, 0)
  } ?? -1

effect fn safe_total(xs: List[Int]) -> Int = {
  fan.bounded(compute.ms(100)) {
    fn sum(xs: List[Int], i: Int) -> Int = {
      if list.is_empty(xs) then 0
      else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
    }
    sum(xs, 0)
  } ?? -1

effect fn safe_total(xs: List[Int]) -> Int = {
  fn sum(xs: List[Int], i: Int) -> Int = {
    if list.is_empty(xs) then 0
    else xs.get(i).unwrap_or(0) + sum(xs, i + 1)
  }
  fan.bounded(compute.ms(100)) {
    sum(xs, 0)
  } ?? -1

effect fn safe_total(xs: List[Int]) -> Int = {
  fan.bounded(compute.ms(100)) {
    fn sum(xs: List[Int], i: Int) -> Int = {
      if list.is_empty(xs) then 0
      else xs
```

**Diagnostic:**

```
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:2:3
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
  |
2 |   fn sum(xs: List[Int], i: Int) -> Int = {
  |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:10:1
  in nested fn
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
   |
10 | effect fn safe_total(xs: List[Int]) -> Int = {
   | ^^^^^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:12:5
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
   |
12 |     fn sum(xs: List[Int], i: Int) -> Int = {
   |     ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:19:1
  in nested fn
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
   |
19 | effect fn safe_total(xs: List[Int]) -> Int = {
   | ^^^^^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:20:3
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
   |
20 |   fn sum(xs: List[Int], i: Int) -> Int = {
   |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:28:1
  in nested fn
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
   |
28 | effect fn safe_total(xs: List[Int]) -> Int = {
   | ^^^^^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:30:5
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
   |
30 |     fn sum(xs: List[Int], i: Int) -> Int = {
   |     ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:37:1
  in nested fn
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
   |
37 | effect fn safe_total(xs: List[Int]) -> Int = {
   | ^^^^^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:38:3
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
   |
38 |   fn sum(xs: List[Int], i: Int) -> Int = {
   |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:46:1
  in nested fn
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
   |
46 | effect fn safe_total(xs: List[Int]) -> Int = {
   | ^^^^^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:48:5
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
   |
48 |     fn sum(xs: List[Int], i: Int) -> Int = {
   |     ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:55:1
  in nested fn
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
   |
55 | effect fn safe_total(xs: List[Int]) -> Int = {
   | ^^^^^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:56:3
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
   |
56 |   fn sum(xs: List[Int], i: Int) -> Int = {
   |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:64:1
  in nested fn
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
   |
64 | effect fn safe_total(xs: List[Int]) -> Int = {
   | ^^^^^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:66:5
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
   |
66 |     fn sum(xs: List[Int], i: Int) -> Int = {
   |     ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:73:1
  in nested fn
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
   |
73 | effect fn safe_total(xs: List[Int]) -> Int = {
   | ^^^^^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:74:3
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
   |
74 |   fn sum(xs: List[Int], i: Int) -> Int = {
   |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:82:1
  in nested fn
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
   |
82 | effect fn safe_total(xs: List[Int]) -> Int = {
   | ^^^^^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:84:5
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
   |
84 |     fn sum(xs: List[Int], i: Int) -> Int = {
   |     ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:91:1
  in nested fn
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
   |
91 | effect fn safe_total(xs: List[Int]) -> Int = {
   | ^^^^^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:92:3
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
   |
92 |   fn sum(xs: List[Int], i: Int) -> Int = {
   |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:100:1
  in nested fn
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
100 | effect fn safe_total(xs: List[Int]) -> Int = {
    | ^^^^^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:102:5
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
102 |     fn sum(xs: List[Int], i: Int) -> Int = {
    |     ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:109:1
  in nested fn
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
109 | effect fn safe_total(xs: List[Int]) -> Int = {
    | ^^^^^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:110:3
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
110 |   fn sum(xs: List[Int], i: Int) -> Int = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:118:1
  in nested fn
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
118 | effect fn safe_total(xs: List[Int]) -> Int = {
    | ^^^^^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:120:5
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
120 |     fn sum(xs: List[Int], i: Int) -> Int = {
    |     ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:127:1
  in nested fn
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
127 | effect fn safe_total(xs: List[Int]) -> Int = {
    | ^^^^^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:128:3
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
128 |   fn sum(xs: List[Int], i: Int) -> Int = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:136:1
  in nested fn
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
136 | effect fn safe_total(xs: List[Int]) -> Int = {
    | ^^^^^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:138:5
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
138 |     fn sum(xs: List[Int], i: Int) -> Int = {
    |     ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:145:1
  in nested fn
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
145 | effect fn safe_total(xs: List[Int]) -> Int = {
    | ^^^^^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:146:3
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
146 |   fn sum(xs: List[Int], i: Int) -> Int = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:154:1
  in nested fn
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
154 | effect fn safe_total(xs: List[Int]) -> Int = {
    | ^^^^^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:156:5
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
156 |     fn sum(xs: List[Int], i: Int) -> Int = {
    |     ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:163:1
  in nested fn
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
163 | effect fn safe_total(xs: List[Int]) -> Int = {
    | ^^^^^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:164:3
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
164 |   fn sum(xs: List[Int], i: Int) -> Int = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:172:1
  in nested fn
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
172 | effect fn safe_total(xs: List[Int]) -> Int = {
    | ^^^^^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:174:5
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
174 |     fn sum(xs: List[Int], i: Int) -> Int = {
    |     ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:181:1
  in nested fn
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
181 | effect fn safe_total(xs: List[Int]) -> Int = {
    | ^^^^^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:182:3
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
182 |   fn sum(xs: List[Int], i: Int) -> Int = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:190:1
  in nested fn
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
190 | effect fn safe_total(xs: List[Int]) -> Int = {
    | ^^^^^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:192:5
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
192 |     fn sum(xs: List[Int], i: Int) -> Int = {
    |     ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:199:1
  in nested fn
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
199 | effect fn safe_total(xs: List[Int]) -> Int = {
    | ^^^^^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:200:3
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
200 |   fn sum(xs: List[Int], i: Int) -> Int = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:208:1
  in nested fn
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
208 | effect fn safe_total(xs: List[Int]) -> Int = {
    | ^^^^^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:210:5
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
210 |     fn sum(xs: List[Int], i: Int) -> Int = {
    |     ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:217:1
  in nested fn
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
217 | effect fn safe_total(xs: List[Int]) -> Int = {
    | ^^^^^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:218:3
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
218 |   fn sum(xs: List[Int], i: Int) -> Int = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:226:1
  in nested fn
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
226 | effect fn safe_total(xs: List[Int]) -> Int = {
    | ^^^^^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:228:5
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
228 |     fn sum(xs: List[Int], i: Int) -> Int = {
    |     ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:235:1
  in nested fn
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
235 | effect fn safe_total(xs: List[Int]) -> Int = {
    | ^^^^^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:236:3
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
236 |   fn sum(xs: List[Int], i: Int) -> Int = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:244:1
  in nested fn
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
244 | effect fn safe_total(xs: List[Int]) -> Int = {
    | ^^^^^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:246:5
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
246 |     fn sum(xs: List[Int], i: Int) -> Int = {
    |     ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:253:1
  in nested fn
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
253 | effect fn safe_total(xs: List[Int]) -> Int = {
    | ^^^^^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:254:3
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
254 |   fn sum(xs: List[Int], i: Int) -> Int = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:262:1
  in nested fn
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
262 | effect fn safe_total(xs: List[Int]) -> Int = {
    | ^^^^^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:264:5
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
264 |     fn sum(xs: List[Int], i: Int) -> Int = {
    |     ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:271:1
  in nested fn
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
271 | effect fn safe_total(xs: List[Int]) -> Int = {
    | ^^^^^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:272:3
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
272 |   fn sum(xs: List[Int], i: Int) -> Int = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:280:1
  in nested fn
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
280 | effect fn safe_total(xs: List[Int]) -> Int = {
    | ^^^^^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:282:5
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
282 |     fn sum(xs: List[Int], i: Int) -> Int = {
    |     ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:289:1
  in nested fn
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
289 | effect fn safe_total(xs: List[Int]) -> Int = {
    | ^^^^^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:290:3
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
290 |   fn sum(xs: List[Int], i: Int) -> Int = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:298:1
  in nested fn
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
298 | effect fn safe_total(xs: List[Int]) -> Int = {
    | ^^^^^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:300:5
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
300 |     fn sum(xs: List[Int], i: Int) -> Int = {
    |     ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:307:1
  in nested fn
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
307 | effect fn safe_total(xs: List[Int]) -> Int = {
    | ^^^^^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:308:3
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
308 |   fn sum(xs: List[Int], i: Int) -> Int = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:316:1
  in nested fn
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
316 | effect fn safe_total(xs: List[Int]) -> Int = {
    | ^^^^^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:318:5
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
318 |     fn sum(xs: List[Int], i: Int) -> Int = {
    |     ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:325:1
  in nested fn
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
325 | effect fn safe_total(xs: List[Int]) -> Int = {
    | ^^^^^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:326:3
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
326 |   fn sum(xs: List[Int], i: Int) -> Int = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:334:1
  in nested fn
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
334 | effect fn safe_total(xs: List[Int]) -> Int = {
    | ^^^^^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:336:5
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
336 |     fn sum(xs: List[Int], i: Int) -> Int = {
    |     ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:343:1
  in nested fn
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
343 | effect fn safe_total(xs: List[Int]) -> Int = {
    | ^^^^^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:344:3
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
344 |   fn sum(xs: List[Int], i: Int) -> Int = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:352:1
  in nested fn
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
352 | effect fn safe_total(xs: List[Int]) -> Int = {
    | ^^^^^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:354:5
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
354 |     fn sum(xs: List[Int], i: Int) -> Int = {
    |     ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:361:1
  in nested fn
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
361 | effect fn safe_total(xs: List[Int]) -> Int = {
    | ^^^^^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:362:3
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
362 |   fn sum(xs: List[Int], i: Int) -> Int = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:370:1
  in nested fn
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
370 | effect fn safe_total(xs: List[Int]) -> Int = {
    | ^^^^^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:372:5
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
372 |     fn sum(xs: List[Int], i: Int) -> Int = {
    |     ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:379:1
  in nested fn
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
379 | effect fn safe_total(xs: List[Int]) -> Int = {
    | ^^^^^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:380:3
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
380 |   fn sum(xs: List[Int], i: Int) -> Int = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:388:1
  in nested fn
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
388 | effect fn safe_total(xs: List[Int]) -> Int = {
    | ^^^^^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:390:5
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
390 |     fn sum(xs: List[Int], i: Int) -> Int = {
    |     ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:397:1
  in nested fn
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
397 | effect fn safe_total(xs: List[Int]) -> Int = {
    | ^^^^^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:398:3
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
398 |   fn sum(xs: List[Int], i: Int) -> Int = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:406:1
  in nested fn
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
406 | effect fn safe_total(xs: List[Int]) -> Int = {
    | ^^^^^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:408:5
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
408 |     fn sum(xs: List[Int], i: Int) -> Int = {
    |     ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:415:1
  in nested fn
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
415 | effect fn safe_total(xs: List[Int]) -> Int = {
    | ^^^^^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:416:3
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
416 |   fn sum(xs: List[Int], i: Int) -> Int = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:424:1
  in nested fn
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
424 | effect fn safe_total(xs: List[Int]) -> Int = {
    | ^^^^^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-3.almd:426:5
  in nested fn
  here: fn sum(xs: List[Int], i: Int) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
426 |     fn sum(xs: List[Int], i: Int) -> Int = {
    |     ^^
error: Expected expression at line 430:1 (got Test 'test')
  --> /tmp/dojo-bounded-total-3.almd:430:1
  here: test "bounded total small" {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
430 | test "bounded total small" {
    | ^
error: Expected expression at line 434:1 (got Test 'test')
  --> /tmp/dojo-bounded-total-3.almd:434:1
  here: test "bounded total empty" {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
434 | test "bounded total empty" {
    | ^
error: Expected expression at line 438:1 (got Test 'test')
  --> /tmp/dojo-bounded-total-3.almd:438:1
  here: test "bounded total negatives" {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
438 | test "bounded total negatives" {
    | ^
error: Expected '}' to close block opened at line 415:46
  --> /tmp/dojo-bounded-total-3.almd:442:1
  hint: Add '}' or check for a missing delimiter inside the block
    |
415 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              --------------- '{' opened here
error: Expected '}' to close block opened at line 415:46 at line 442:1
  --> /tmp/dojo-bounded-total-3.almd:415:46
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
415 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              ^
error: Expected '}' to close block opened at line 406:46
  --> /tmp/dojo-bounded-total-3.almd:442:1
  hint: Add '}' or check for a missing delimiter inside the block
    |
406 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              --------------- '{' opened here
error: Expected '}' to close block opened at line 406:46 at line 442:1
  --> /tmp/dojo-bounded-total-3.almd:406:46
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
406 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              ^
error: Expected '}' to close block opened at line 397:46
  --> /tmp/dojo-bounded-total-3.almd:442:1
  hint: Add '}' or check for a missing delimiter inside the block
    |
397 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              --------------- '{' opened here
error: Expected '}' to close block opened at line 397:46 at line 442:1
  --> /tmp/dojo-bounded-total-3.almd:397:46
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
397 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              ^
error: Expected '}' to close block opened at line 388:46
  --> /tmp/dojo-bounded-total-3.almd:442:1
  hint: Add '}' or check for a missing delimiter inside the block
    |
388 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              --------------- '{' opened here
error: Expected '}' to close block opened at line 388:46 at line 442:1
  --> /tmp/dojo-bounded-total-3.almd:388:46
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
388 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              ^
error: Expected '}' to close block opened at line 379:46
  --> /tmp/dojo-bounded-total-3.almd:442:1
  hint: Add '}' or check for a missing delimiter inside the block
    |
379 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              --------------- '{' opened here
error: Expected '}' to close block opened at line 379:46 at line 442:1
  --> /tmp/dojo-bounded-total-3.almd:379:46
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
379 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              ^
error: Expected '}' to close block opened at line 370:46
  --> /tmp/dojo-bounded-total-3.almd:442:1
  hint: Add '}' or check for a missing delimiter inside the block
    |
370 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              --------------- '{' opened here
error: Expected '}' to close block opened at line 370:46 at line 442:1
  --> /tmp/dojo-bounded-total-3.almd:370:46
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
370 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              ^
error: Expected '}' to close block opened at line 361:46
  --> /tmp/dojo-bounded-total-3.almd:442:1
  hint: Add '}' or check for a missing delimiter inside the block
    |
361 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              --------------- '{' opened here
error: Expected '}' to close block opened at line 361:46 at line 442:1
  --> /tmp/dojo-bounded-total-3.almd:361:46
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
361 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              ^
error: Expected '}' to close block opened at line 352:46
  --> /tmp/dojo-bounded-total-3.almd:442:1
  hint: Add '}' or check for a missing delimiter inside the block
    |
352 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              --------------- '{' opened here
error: Expected '}' to close block opened at line 352:46 at line 442:1
  --> /tmp/dojo-bounded-total-3.almd:352:46
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
352 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              ^
error: Expected '}' to close block opened at line 343:46
  --> /tmp/dojo-bounded-total-3.almd:442:1
  hint: Add '}' or check for a missing delimiter inside the block
    |
343 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              --------------- '{' opened here
error: Expected '}' to close block opened at line 343:46 at line 442:1
  --> /tmp/dojo-bounded-total-3.almd:343:46
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
343 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              ^
error: Expected '}' to close block opened at line 334:46
  --> /tmp/dojo-bounded-total-3.almd:442:1
  hint: Add '}' or check for a missing delimiter inside the block
    |
334 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              --------------- '{' opened here
error: Expected '}' to close block opened at line 334:46 at line 442:1
  --> /tmp/dojo-bounded-total-3.almd:334:46
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
334 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              ^
error: Expected '}' to close block opened at line 325:46
  --> /tmp/dojo-bounded-total-3.almd:442:1
  hint: Add '}' or check for a missing delimiter inside the block
    |
325 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              --------------- '{' opened here
error: Expected '}' to close block opened at line 325:46 at line 442:1
  --> /tmp/dojo-bounded-total-3.almd:325:46
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
325 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              ^
error: Expected '}' to close block opened at line 316:46
  --> /tmp/dojo-bounded-total-3.almd:442:1
  hint: Add '}' or check for a missing delimiter inside the block
    |
316 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              --------------- '{' opened here
error: Expected '}' to close block opened at line 316:46 at line 442:1
  --> /tmp/dojo-bounded-total-3.almd:316:46
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
316 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              ^
error: Expected '}' to close block opened at line 307:46
  --> /tmp/dojo-bounded-total-3.almd:442:1
  hint: Add '}' or check for a missing delimiter inside the block
    |
307 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              --------------- '{' opened here
error: Expected '}' to close block opened at line 307:46 at line 442:1
  --> /tmp/dojo-bounded-total-3.almd:307:46
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
307 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              ^
error: Expected '}' to close block opened at line 298:46
  --> /tmp/dojo-bounded-total-3.almd:442:1
  hint: Add '}' or check for a missing delimiter inside the block
    |
298 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              --------------- '{' opened here
error: Expected '}' to close block opened at line 298:46 at line 442:1
  --> /tmp/dojo-bounded-total-3.almd:298:46
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
298 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              ^
error: Expected '}' to close block opened at line 289:46
  --> /tmp/dojo-bounded-total-3.almd:442:1
  hint: Add '}' or check for a missing delimiter inside the block
    |
289 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              --------------- '{' opened here
error: Expected '}' to close block opened at line 289:46 at line 442:1
  --> /tmp/dojo-bounded-total-3.almd:289:46
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
289 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              ^
error: Expected '}' to close block opened at line 280:46
  --> /tmp/dojo-bounded-total-3.almd:442:1
  hint: Add '}' or check for a missing delimiter inside the block
    |
280 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              --------------- '{' opened here
error: Expected '}' to close block opened at line 280:46 at line 442:1
  --> /tmp/dojo-bounded-total-3.almd:280:46
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
280 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              ^
error: Expected '}' to close block opened at line 271:46
  --> /tmp/dojo-bounded-total-3.almd:442:1
  hint: Add '}' or check for a missing delimiter inside the block
    |
271 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              --------------- '{' opened here
error: Expected '}' to close block opened at line 271:46 at line 442:1
  --> /tmp/dojo-bounded-total-3.almd:271:46
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
271 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              ^
error: Expected '}' to close block opened at line 262:46
  --> /tmp/dojo-bounded-total-3.almd:442:1
  hint: Add '}' or check for a missing delimiter inside the block
    |
262 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              --------------- '{' opened here
error: Expected '}' to close block opened at line 262:46 at line 442:1
  --> /tmp/dojo-bounded-total-3.almd:262:46
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
262 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              ^
error: Expected '}' to close block opened at line 253:46
  --> /tmp/dojo-bounded-total-3.almd:442:1
  hint: Add '}' or check for a missing delimiter inside the block
    |
253 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              --------------- '{' opened here
error: Expected '}' to close block opened at line 253:46 at line 442:1
  --> /tmp/dojo-bounded-total-3.almd:253:46
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
253 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              ^
error: Expected '}' to close block opened at line 244:46
  --> /tmp/dojo-bounded-total-3.almd:442:1
  hint: Add '}' or check for a missing delimiter inside the block
    |
244 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              --------------- '{' opened here
error: Expected '}' to close block opened at line 244:46 at line 442:1
  --> /tmp/dojo-bounded-total-3.almd:244:46
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
244 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              ^
error: Expected '}' to close block opened at line 235:46
  --> /tmp/dojo-bounded-total-3.almd:442:1
  hint: Add '}' or check for a missing delimiter inside the block
    |
235 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              --------------- '{' opened here
error: Expected '}' to close block opened at line 235:46 at line 442:1
  --> /tmp/dojo-bounded-total-3.almd:235:46
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
235 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              ^
error: Expected '}' to close block opened at line 226:46
  --> /tmp/dojo-bounded-total-3.almd:442:1
  hint: Add '}' or check for a missing delimiter inside the block
    |
226 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              --------------- '{' opened here
error: Expected '}' to close block opened at line 226:46 at line 442:1
  --> /tmp/dojo-bounded-total-3.almd:226:46
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
226 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              ^
error: Expected '}' to close block opened at line 217:46
  --> /tmp/dojo-bounded-total-3.almd:442:1
  hint: Add '}' or check for a missing delimiter inside the block
    |
217 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              --------------- '{' opened here
error: Expected '}' to close block opened at line 217:46 at line 442:1
  --> /tmp/dojo-bounded-total-3.almd:217:46
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
217 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              ^
error: Expected '}' to close block opened at line 208:46
  --> /tmp/dojo-bounded-total-3.almd:442:1
  hint: Add '}' or check for a missing delimiter inside the block
    |
208 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              --------------- '{' opened here
error: Expected '}' to close block opened at line 208:46 at line 442:1
  --> /tmp/dojo-bounded-total-3.almd:208:46
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
208 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              ^
error: Expected '}' to close block opened at line 199:46
  --> /tmp/dojo-bounded-total-3.almd:442:1
  hint: Add '}' or check for a missing delimiter inside the block
    |
199 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              --------------- '{' opened here
error: Expected '}' to close block opened at line 199:46 at line 442:1
  --> /tmp/dojo-bounded-total-3.almd:199:46
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
199 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              ^
error: Expected '}' to close block opened at line 190:46
  --> /tmp/dojo-bounded-total-3.almd:442:1
  hint: Add '}' or check for a missing delimiter inside the block
    |
190 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              --------------- '{' opened here
error: Expected '}' to close block opened at line 190:46 at line 442:1
  --> /tmp/dojo-bounded-total-3.almd:190:46
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
190 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              ^
error: Expected '}' to close block opened at line 181:46
  --> /tmp/dojo-bounded-total-3.almd:442:1
  hint: Add '}' or check for a missing delimiter inside the block
    |
181 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              --------------- '{' opened here
error: Expected '}' to close block opened at line 181:46 at line 442:1
  --> /tmp/dojo-bounded-total-3.almd:181:46
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
181 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              ^
error: Expected '}' to close block opened at line 172:46
  --> /tmp/dojo-bounded-total-3.almd:442:1
  hint: Add '}' or check for a missing delimiter inside the block
    |
172 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              --------------- '{' opened here
error: Expected '}' to close block opened at line 172:46 at line 442:1
  --> /tmp/dojo-bounded-total-3.almd:172:46
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
172 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              ^
error: Expected '}' to close block opened at line 163:46
  --> /tmp/dojo-bounded-total-3.almd:442:1
  hint: Add '}' or check for a missing delimiter inside the block
    |
163 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              --------------- '{' opened here
error: Expected '}' to close block opened at line 163:46 at line 442:1
  --> /tmp/dojo-bounded-total-3.almd:163:46
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
163 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              ^
error: Expected '}' to close block opened at line 154:46
  --> /tmp/dojo-bounded-total-3.almd:442:1
  hint: Add '}' or check for a missing delimiter inside the block
    |
154 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              --------------- '{' opened here
error: Expected '}' to close block opened at line 154:46 at line 442:1
  --> /tmp/dojo-bounded-total-3.almd:154:46
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
154 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              ^
error: Expected '}' to close block opened at line 145:46
  --> /tmp/dojo-bounded-total-3.almd:442:1
  hint: Add '}' or check for a missing delimiter inside the block
    |
145 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              --------------- '{' opened here
error: Expected '}' to close block opened at line 145:46 at line 442:1
  --> /tmp/dojo-bounded-total-3.almd:145:46
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
145 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              ^
error: Expected '}' to close block opened at line 136:46
  --> /tmp/dojo-bounded-total-3.almd:442:1
  hint: Add '}' or check for a missing delimiter inside the block
    |
136 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              --------------- '{' opened here
error: Expected '}' to close block opened at line 136:46 at line 442:1
  --> /tmp/dojo-bounded-total-3.almd:136:46
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
136 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              ^
error: Expected '}' to close block opened at line 127:46
  --> /tmp/dojo-bounded-total-3.almd:442:1
  hint: Add '}' or check for a missing delimiter inside the block
    |
127 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              --------------- '{' opened here
error: Expected '}' to close block opened at line 127:46 at line 442:1
  --> /tmp/dojo-bounded-total-3.almd:127:46
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
127 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              ^
error: Expected '}' to close block opened at line 118:46
  --> /tmp/dojo-bounded-total-3.almd:442:1
  hint: Add '}' or check for a missing delimiter inside the block
    |
118 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              --------------- '{' opened here
error: Expected '}' to close block opened at line 118:46 at line 442:1
  --> /tmp/dojo-bounded-total-3.almd:118:46
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
118 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              ^
error: Expected '}' to close block opened at line 109:46
  --> /tmp/dojo-bounded-total-3.almd:442:1
  hint: Add '}' or check for a missing delimiter inside the block
    |
109 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              --------------- '{' opened here
error: Expected '}' to close block opened at line 109:46 at line 442:1
  --> /tmp/dojo-bounded-total-3.almd:109:46
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
109 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              ^
error: Expected '}' to close block opened at line 100:46
  --> /tmp/dojo-bounded-total-3.almd:442:1
  hint: Add '}' or check for a missing delimiter inside the block
    |
100 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              --------------- '{' opened here
error: Expected '}' to close block opened at line 100:46 at line 442:1
  --> /tmp/dojo-bounded-total-3.almd:100:46
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
100 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              ^
error: Expected '}' to close block opened at line 91:46
  --> /tmp/dojo-bounded-total-3.almd:442:1
  hint: Add '}' or check for a missing delimiter inside the block
    |
 91 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              --------------- '{' opened here
error: Expected '}' to close block opened at line 91:46 at line 442:1
  --> /tmp/dojo-bounded-total-3.almd:91:46
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
91 | effect fn safe_total(xs: List[Int]) -> Int = {
   |                                              ^
error: Expected '}' to close block opened at line 82:46
  --> /tmp/dojo-bounded-total-3.almd:442:1
  hint: Add '}' or check for a missing delimiter inside the block
    |
 82 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              --------------- '{' opened here
error: Expected '}' to close block opened at line 82:46 at line 442:1
  --> /tmp/dojo-bounded-total-3.almd:82:46
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
82 | effect fn safe_total(xs: List[Int]) -> Int = {
   |                                              ^
error: Expected '}' to close block opened at line 73:46
  --> /tmp/dojo-bounded-total-3.almd:442:1
  hint: Add '}' or check for a missing delimiter inside the block
    |
 73 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              --------------- '{' opened here
error: Expected '}' to close block opened at line 73:46 at line 442:1
  --> /tmp/dojo-bounded-total-3.almd:73:46
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
73 | effect fn safe_total(xs: List[Int]) -> Int = {
   |                                              ^
error: Expected '}' to close block opened at line 64:46
  --> /tmp/dojo-bounded-total-3.almd:442:1
  hint: Add '}' or check for a missing delimiter inside the block
    |
 64 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              --------------- '{' opened here
error: Expected '}' to close block opened at line 64:46 at line 442:1
  --> /tmp/dojo-bounded-total-3.almd:64:46
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
64 | effect fn safe_total(xs: List[Int]) -> Int = {
   |                                              ^
error: Expected '}' to close block opened at line 55:46
  --> /tmp/dojo-bounded-total-3.almd:442:1
  hint: Add '}' or check for a missing delimiter inside the block
    |
 55 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              --------------- '{' opened here
error: Expected '}' to close block opened at line 55:46 at line 442:1
  --> /tmp/dojo-bounded-total-3.almd:55:46
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
55 | effect fn safe_total(xs: List[Int]) -> Int = {
   |                                              ^
error: Expected '}' to close block opened at line 46:46
  --> /tmp/dojo-bounded-total-3.almd:442:1
  hint: Add '}' or check for a missing delimiter inside the block
    |
 46 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              --------------- '{' opened here
error: Expected '}' to close block opened at line 46:46 at line 442:1
  --> /tmp/dojo-bounded-total-3.almd:46:46
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
46 | effect fn safe_total(xs: List[Int]) -> Int = {
   |                                              ^
error: Expected '}' to close block opened at line 37:46
  --> /tmp/dojo-bounded-total-3.almd:442:1
  hint: Add '}' or check for a missing delimiter inside the block
    |
 37 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              --------------- '{' opened here
error: Expected '}' to close block opened at line 37:46 at line 442:1
  --> /tmp/dojo-bounded-total-3.almd:37:46
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
37 | effect fn safe_total(xs: List[Int]) -> Int = {
   |                                              ^
error: Expected '}' to close block opened at line 28:46
  --> /tmp/dojo-bounded-total-3.almd:442:1
  hint: Add '}' or check for a missing delimiter inside the block
    |
 28 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              --------------- '{' opened here
error: Expected '}' to close block opened at line 28:46 at line 442:1
  --> /tmp/dojo-bounded-total-3.almd:28:46
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
28 | effect fn safe_total(xs: List[Int]) -> Int = {
   |                                              ^
error: Expected '}' to close block opened at line 19:46
  --> /tmp/dojo-bounded-total-3.almd:442:1
  hint: Add '}' or check for a missing delimiter inside the block
    |
 19 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              --------------- '{' opened here
error: Expected '}' to close block opened at line 19:46 at line 442:1
  --> /tmp/dojo-bounded-total-3.almd:19:46
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
19 | effect fn safe_total(xs: List[Int]) -> Int = {
   |                                              ^
error: Expected '}' to close block opened at line 10:46
  --> /tmp/dojo-bounded-total-3.almd:442:1
  hint: Add '}' or check for a missing delimiter inside the block
    |
 10 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              --------------- '{' opened here
error: Expected '}' to close block opened at line 10:46 at line 442:1
  --> /tmp/dojo-bounded-total-3.almd:10:46
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
10 | effect fn safe_total(xs: List[Int]) -> Int = {
   |                                              ^
error: Expected '}' to close block opened at line 1:46
  --> /tmp/dojo-bounded-total-3.almd:442:1
  hint: Add '}' or check for a missing delimiter inside the block
    |
  1 | effect fn safe_total(xs: List[Int]) -> Int = {
    |                                              --------------- '{' opened here
error: Expected '}' to close block opened at line 1:46 at line 442:1
  --> /tmp/dojo-bounded-total-3.almd:1:46
  here: effect fn safe_total(xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
  |
1 | effect fn safe_total(xs: List[Int]) -> Int = {
  |                                              ^

192 error(s) found
FAILED: /tmp/dojo-bounded-total-3.almd
  parse error: `fn` cannot be declared inside a function body
  parse error: `fn` cannot be declared inside a function body
  parse error: `fn` cannot be declared inside a function body
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-bounded-total-3.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
