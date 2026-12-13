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
error[E009]: cannot reassign immutable binding 'low'
  --> /tmp/dojo-binary-search-0.almd:10:19
  in low = ...
  here: low = mid + 1
  hint: Use 'var low = ...' instead of 'let low = ...' to declare a mutable variable
  try:
      // let low = ...  →  var low = ...
      var low = <initial value>
   |
 2 |   let low = 0
   |   ------------------- 'low' declared here
...
10 |       low = mid + 1
   |                   ^
error[E009]: cannot reassign immutable binding 'high'
  --> /tmp/dojo-binary-search-0.almd:12:20
  in high = ...
  here: high = mid - 1
  hint: Use 'var high = ...' instead of 'let high = ...' to declare a mutable variable
  try:
      // let high = ...  →  var high = ...
      var high = <initial value>
   |
 3 |   let high = list.len(xs) - 1
   |   -------------------- 'high' declared here
...
12 |       high = mid - 1
   |                    ^
error[E001]: type mismatch in if branches: expected Option[Int] but got Unit — the `then` branch at line 8 fixed the type to Option[Int]
  --> /tmp/dojo-binary-search-0.almd:9:12
  in if branches
  here: } else if mid_val < target {
  hint: Both branches of `if/then/else` must have the same type
  try:
      // an if-arm is a statement (e.g. `x = y` or a bare `let`) — returns Unit.
      // if/else is an *expression*: both arms must produce Option[Int]. Rebind via let instead:
      //   let new_x = if cond then <then-value> else <else-value>
      // Or for loop-like state, use recursion:
      //   fn step(x: Option[Int]) -> Option[Int] = if cond then step(<update>) else x
  |
9 |     } else if mid_val < target {
  |            ^^

5 error(s) found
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
  var low = 0
  var high = list.len(xs) - 1
  while low <= high {
    var mid = (low + high) / 2
    var mid_val = list.get(xs, mid) ?? 0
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
  --> /tmp/dojo-binary-search-1.almd:7:26
  in if
  here: if mid_val == target {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
  |
7 |     if mid_val == target {
  |                          ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-binary-search-1.almd:9:32
  in if
  here: } else if mid_val < target {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
  |
9 |     } else if mid_val < target {
  |                                ^
error[E001]: type mismatch in if branches: expected Option[Int] but got Unit — the `then` branch at line 8 fixed the type to Option[Int]
  --> /tmp/dojo-binary-search-1.almd:9:12
  in if branches
  here: } else if mid_val < target {
  hint: Both branches of `if/then/else` must have the same type
  try:
      // an if-arm is a statement (e.g. `x = y` or a bare `let`) — returns Unit.
      // if/else is an *expression*: both arms must produce Option[Int]. Rebind via let instead:
      //   let new_x = if cond then <then-value> else <else-value>
      // Or for loop-like state, use recursion:
      //   fn step(x: Option[Int]) -> Option[Int] = if cond then step(<update>) else x
  |
9 |     } else if mid_val < target {
  |            ^^

3 error(s) found
FAILED: /tmp/dojo-binary-search-1.almd
  parse error: if requires 'then', not a brace block
  parse error: if requires 'then', not a brace block
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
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
    var mid_val = list.get(xs, mid) ?? 0
    if mid_val == target then some(mid) else none
    else if mid_val < target then low = mid + 1
    else high = mid - 1
  }
  none
}
```

**Diagnostic:**

```
error: Expected expression at line 8:5 (got Else 'else')
  --> /tmp/dojo-binary-search-2.almd:8:5
  here: else if mid_val < target then low = mid + 1
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
  |
8 |     else if mid_val < target then low = mid + 1
  |     ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 11:3 (got None 'none')
  --> /tmp/dojo-binary-search-2.almd:11:3
  here: none
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
11 |   none
   |   ^
error[E001]: type mismatch in fn 'binary_search': expected Option[Int] but got Unit
  --> /tmp/dojo-binary-search-2.almd:3:29
  in fn 'binary_search'
  here: var high = list.len(xs) - 1
  hint: Fix the expression type or change the expected type
  try:
      // fn body ends with a statement (returns Unit); add a final expression that evaluates to Option[Int]:
      //   let tmp = <computation>
      //   tmp                            // <-- the returned value
      // Or inline:
      //   <expression>                   // must have type Option[Int]
  |
3 |   var high = list.len(xs) - 1
  |                             ^

3 error(s) found
FAILED: /tmp/dojo-binary-search-2.almd
  parse error: Expected expression at line 8:5 (got Else 'else')
  parse error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 11:3 (got None 'none')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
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
    var mid_val = list.get(xs, mid) ?? 0
    if mid_val == target then some(mid) else if mid_val < target then some(list.binary_search(xs, target)) else none
  }
  none
}
```

**Diagnostic:**

```
error[E001]: type mismatch in if branches: expected Option[Int] but got Option[Option[Int]] — the `then` branch at line 7 fixed the type to Option[Int]
  --> /tmp/dojo-binary-search-3.almd:7:46
  in if branches
  here: if mid_val == target then some(mid) else if mid_val < target then some(list.binary_search(xs, target)) else none
  hint: Both branches of `if/then/else` must have the same type
  |
7 |     if mid_val == target then some(mid) else if mid_val < target then some(list.binary_search(xs, target)) else none
  |                                              ^^

1 error(s) found
FAILED: /tmp/dojo-binary-search-3.almd
Compile error for /tmp/dojo-binary-search-3.almd:
compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
