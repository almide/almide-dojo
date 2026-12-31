# binary-search

- **model**: `cf:@cf/meta/llama-3.1-8b-instruct`
- **state**: `measured`
- **success**: no
- **retries**: 3
- **category**: type-error
- **diagnostic code**: `E001`

## Attempts

### Attempt 1 (FAIL)

```almide
fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  let low = 0
  let high = list.len(xs) - 1
  while low <= high {
    let mid = (low + high) / 2
    let mid_val = list.get(xs, mid) ?? 0
    if mid_val == target {
      return some(mid)
    } else if mid_val < target {
      low = mid + 1
    } else {
      high = mid - 1
    }
  }
  none
}
```

**Diagnostic:**

```
error: if requires 'then', not a brace block
  --> /tmp/dojo-binary-search-0.almd:7:26
  in if
  here: if mid_val == target {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
  |
7 |     if mid_val == target {
  |                          ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-binary-search-0.almd:9:32
  in if
  here: } else if mid_val < target {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
  |
9 |     } else if mid_val < target {
  |                                ^

2 error(s) found
FAILED: /tmp/dojo-binary-search-0.almd
  parse error: if requires 'then', not a brace block
  parse error: if requires 'then', not a brace block
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-binary-search-0.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (FAIL)

```almide
fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  let low = 0
  let high = list.len(xs) - 1
  while low <= high {
    let mid = (low + high) / 2
    let mid_val = list.get(xs, mid) ?? 0
    if mid_val == target then some(mid) else none
    if mid_val < target then low = mid + 1 else high = mid - 1
  }
  none
}
```

**Diagnostic:**

```
error[E009]: cannot reassign immutable binding 'low'
  --> /tmp/dojo-binary-search-1.almd:8:42
  in low = ...
  here: if mid_val < target then low = mid + 1 else high = mid - 1
  hint: Use 'var low = ...' instead of 'let low = ...' to declare a mutable variable
  try:
      // let low = ...  →  var low = ...
      var low = <initial value>
  |
2 |   let low = 0
  |   ------------------- 'low' declared here
...
8 |     if mid_val < target then low = mid + 1 else high = mid - 1
  |                                          ^
error[E009]: cannot reassign immutable binding 'high'
  --> /tmp/dojo-binary-search-1.almd:8:62
  in high = ...
  here: if mid_val < target then low = mid + 1 else high = mid - 1
  hint: Use 'var high = ...' instead of 'let high = ...' to declare a mutable variable
  try:
      // let high = ...  →  var high = ...
      var high = <initial value>
  |
3 |   let high = list.len(xs) - 1
  |   -------------------- 'high' declared here
...
8 |     if mid_val < target then low = mid + 1 else high = mid - 1
  |                                                              ^
error[E042]: this statement discards a value of type `Option[Int]` — the statement does nothing
  --> /tmp/dojo-binary-search-1.almd:7:31
  in unused value
  here: if mid_val == target then some(mid) else none
  hint: Nothing reads this `Option[Int]`, and the call is not declared `effect` and takes no `mut` parameter, so the statement does nothing. Use the value (a copy function returns the new value: `m = map.set(m, k, v)`), or discard it on purpose with `let _ = expr` (ADR-0050).
  |
7 |     if mid_val == target then some(mid) else none
  |                               ^^^^
error[E042]: this statement discards a value of type `Option[Int]` — the statement does nothing
  --> /tmp/dojo-binary-search-1.almd:7:46
  in unused value
  here: if mid_val == target then some(mid) else none
  hint: Nothing reads this `Option[Int]`, and the call is not declared `effect` and takes no `mut` parameter, so the statement does nothing. Use the value (a copy function returns the new value: `m = map.set(m, k, v)`), or discard it on purpose with `let _ = expr` (ADR-0050).
  |
7 |     if mid_val == target then some(mid) else none
  |                                              ^^^^

4 error(s) found
FAILED: /tmp/dojo-binary-search-1.almd
Compile error for /tmp/dojo-binary-search-1.almd:
compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 3 (FAIL)

```almide
fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  var low = 0
  var high = list.len(xs) - 1
  while low <= high {
    var mid = (low + high) / 2
    let mid_val = list.get(xs, mid) ?? 0
    if mid_val == target then return some(mid)
    if mid_val < target then low = mid + 1 else high = mid - 1
  }
  none
}
```

**Diagnostic:**

```
error[E001]: type mismatch in if branches: expected Option[Int] but got Unit — the `then` branch at line 7 fixed the type to Option[Int]
  --> /tmp/dojo-binary-search-2.almd:7:5
  in if branches
  here: if mid_val == target then some(mid)
  hint: Both branches of `if/then/else` must have the same type
  try:
      // an if-arm is a statement (e.g. `x = y` or a bare `let`) — returns Unit.
      // if/else is an *expression*: both arms must produce Option[Int]. Rebind via let instead:
      //   let new_x = if cond then <then-value> else <else-value>
      // Or for loop-like state, use recursion:
      //   fn step(x: Option[Int]) -> Option[Int] = if cond then step(<update>) else x
  |
7 |     if mid_val == target then some(mid)
  |     ^^
error[E042]: this statement discards a value of type `Option[Int]` — the statement does nothing
  --> /tmp/dojo-binary-search-2.almd:7:31
  in unused value
  here: if mid_val == target then some(mid)
  hint: Nothing reads this `Option[Int]`, and the call is not declared `effect` and takes no `mut` parameter, so the statement does nothing. Use the value (a copy function returns the new value: `m = map.set(m, k, v)`), or discard it on purpose with `let _ = expr` (ADR-0050).
  |
7 |     if mid_val == target then some(mid)
  |                               ^^^^

2 error(s) found
FAILED: /tmp/dojo-binary-search-2.almd
Compile error for /tmp/dojo-binary-search-2.almd:
compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 4 (FAIL)

```almide
fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  var low = 0
  var high = list.len(xs) - 1
  while low <= high {
    var mid = (low + high) / 2
    let mid_val = list.get(xs, mid) ?? 0
    if mid_val == target then {
      return some(mid)
    } else if mid_val < target then {
      low = mid + 1
    } else {
      high = mid - 1
    }
  }
  none
}
```

**Diagnostic:**

```
error[E001]: type mismatch in if branches: expected Option[Int] but got Unit — the `then` branch at line 8 fixed the type to Option[Int]
  --> /tmp/dojo-binary-search-3.almd:9:12
  in if branches
  here: } else if mid_val < target then {
  hint: Both branches of `if/then/else` must have the same type
  try:
      // an if-arm is a statement (e.g. `x = y` or a bare `let`) — returns Unit.
      // if/else is an *expression*: both arms must produce Option[Int]. Rebind via let instead:
      //   let new_x = if cond then <then-value> else <else-value>
      // Or for loop-like state, use recursion:
      //   fn step(x: Option[Int]) -> Option[Int] = if cond then step(<update>) else x
  |
9 |     } else if mid_val < target then {
  |            ^^
error[E042]: this statement discards a value of type `Option[Int]` — the statement does nothing
  --> /tmp/dojo-binary-search-3.almd:8:7
  in unused value
  here: some(mid)
  hint: Nothing reads this `Option[Int]`, and the call is not declared `effect` and takes no `mut` parameter, so the statement does nothing. Use the value (a copy function returns the new value: `m = map.set(m, k, v)`), or discard it on purpose with `let _ = expr` (ADR-0050).
  |
8 |       some(mid)
  |       ^^^^

2 error(s) found
FAILED: /tmp/dojo-binary-search-3.almd
Compile error for /tmp/dojo-binary-search-3.almd:
compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
