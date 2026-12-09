# binary-search

- **model**: `cf:@cf/meta/llama-3.3-70b-instruct-fp8-fast`
- **state**: `measured`
- **success**: no
- **retries**: 3
- **category**: parse-error

## Attempts

### Attempt 1 (FAIL)

```almide
fn binary_search(xs: List[Int], target: Int) -> Option[Int] = 
  if list.is_empty(xs) then none
  else 
    let low = 0
    let high = list.len(xs) - 1
    let rec search(low: Int, high: Int) = 
      if low > high then none
      else 
        let mid = (low + high) / 2
        let mid_val = list.get(xs, mid) ?? -1
        if mid_val == target then some(mid)
        else if mid_val < target then search(mid + 1, high)
        else search(low, mid - 1)
    in search(low, high)
```

**Diagnostic:**

```
error: 'let' is not an expression in Almide
  --> /tmp/dojo-binary-search-0.almd:4:5
  in let-in
  here: let low = 0
  hint: Lists are immutable — use `+` to build a new list: `some(stack + [item])`. If you need a temporary binding, use a block: `{ let x = expr; body }`
  |
4 |     let low = 0
  |     ^^^
error: 'let' is not an expression in Almide at line 4:5
  --> /tmp/dojo-binary-search-0.almd:4:5
  here: let low = 0
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
  |
4 |     let low = 0
  |     ^

2 error(s) found
FAILED: /tmp/dojo-binary-search-0.almd
  parse error: 'let' is not an expression in Almide
  parse error: 'let' is not an expression in Almide at line 4:5
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-binary-search-0.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (FAIL)

```almide
fn binary_search(xs: List[Int], target: Int) -> Option[Int] = 
  if list.is_empty(xs) then none
  else 
    {
      let low = 0
      let high = list.len(xs) - 1
      let rec search(low: Int, high: Int) = 
        if low > high then none
        else 
          {
            let mid = (low + high) / 2
            let mid_val = list.get(xs, mid) ?? -1
            if mid_val == target then some(mid)
            else if mid_val < target then search(mid + 1, high)
            else search(low, mid - 1)
          }
      in search(low, high)
    }
```

**Diagnostic:**

```
error: `let rec` is OCaml/SML syntax; Almide functions are recursive by default
  --> /tmp/dojo-binary-search-1.almd:7:11
  in let rec
  here: let rec search(low: Int, high: Int) =
  hint: Define recursive functions at top level: `fn name(args) -> ReturnType = body`. Almide has no `let rec` — call the fn directly, including from its own body.
  try:
      fn fact(n: Int) -> Int =
          if n == 0 then 1 else n * fact(n - 1)
  |
7 |       let rec search(low: Int, high: Int) =
  |           ^^^
error: Expected expression at line 17:7 (got In 'in')
  --> /tmp/dojo-binary-search-1.almd:17:7
  here: in search(low, high)
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
17 |       in search(low, high)
   |       ^
error[E002]: undefined function 'search'
  --> /tmp/dojo-binary-search-1.almd:14:43
  in call to search()
  here: else if mid_val < target then search(mid + 1, high)
  hint: Check the function name
   |
14 |             else if mid_val < target then search(mid + 1, high)
   |                                           ^^^^^^
error[E002]: undefined function 'search'
  --> /tmp/dojo-binary-search-1.almd:15:18
  in call to search()
  here: else search(low, mid - 1)
  hint: Check the function name
   |
15 |             else search(low, mid - 1)
   |                  ^^^^^^
error[E001]: type mismatch in if branches: expected Option[Int] but got Unit — Option[Int] is the declared return type, and the branch at line 2 produces it
  --> /tmp/dojo-binary-search-1.almd:4:5
  in if branches
  here: {
  hint: Both branches of `if/then/else` must have the same type
  try:
      // an if-arm is a statement (e.g. `x = y` or a bare `let`) — returns Unit.
      // if/else is an *expression*: both arms must produce Option[Int]. Rebind via let instead:
      //   let new_x = if cond then <then-value> else <else-value>
      // Or for loop-like state, use recursion:
      //   fn step(x: Option[Int]) -> Option[Int] = if cond then step(<update>) else x
  |
4 |     {
  |     ^

5 error(s) found
FAILED: /tmp/dojo-binary-search-1.almd
  parse error: `let rec` is OCaml/SML syntax; Almide functions are recursive by default
  parse error: Expected expression at line 17:7 (got In 'in')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-binary-search-1.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 3 (FAIL)

```almide
fn binary_search(xs: List[Int], target: Int) -> Option[Int] = 
  if list.is_empty(xs) then none
  else 
    let low = 0
    let high = list.len(xs) - 1
    let search(low: Int, high: Int) -> Option[Int] = 
      if low > high then none
      else 
        let mid = (low + high) / 2
        let mid_val = list.get(xs, mid) ?? -1
        if mid_val == target then some(mid)
        else if mid_val < target then search(mid + 1, high)
        else search(low, mid - 1)
    in search(low, high)
```

**Diagnostic:**

```
error: 'let' is not an expression in Almide
  --> /tmp/dojo-binary-search-2.almd:4:5
  in let-in
  here: let low = 0
  hint: Lists are immutable — use `+` to build a new list: `some(stack + [item])`. If you need a temporary binding, use a block: `{ let x = expr; body }`
  |
4 |     let low = 0
  |     ^^^
error: 'let' is not an expression in Almide at line 4:5
  --> /tmp/dojo-binary-search-2.almd:4:5
  here: let low = 0
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
  |
4 |     let low = 0
  |     ^

2 error(s) found
FAILED: /tmp/dojo-binary-search-2.almd
  parse error: 'let' is not an expression in Almide
  parse error: 'let' is not an expression in Almide at line 4:5
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-binary-search-2.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 4 (FAIL)

```almide
fn binary_search(xs: List[Int], target: Int) -> Option[Int] = 
  if list.is_empty(xs) then none
  else 
    {
      let low = 0
      let high = list.len(xs) - 1
      let rec search(low: Int, high: Int) -> Option[Int] = 
        if low > high then none
        else 
          {
            let mid = (low + high) / 2
            let mid_val = list.get(xs, mid) ?? -1
            if mid_val == target then some(mid)
            else if mid_val < target then search(mid + 1, high)
            else search(low, mid - 1)
          }
      in search(low, high)
    }
```

**Diagnostic:**

```
error: `let rec` is OCaml/SML syntax; Almide functions are recursive by default
  --> /tmp/dojo-binary-search-3.almd:7:11
  in let rec
  here: let rec search(low: Int, high: Int) -> Option[Int] =
  hint: Define recursive functions at top level: `fn name(args) -> ReturnType = body`. Almide has no `let rec` — call the fn directly, including from its own body.
  try:
      fn fact(n: Int) -> Int =
          if n == 0 then 1 else n * fact(n - 1)
  |
7 |       let rec search(low: Int, high: Int) -> Option[Int] =
  |           ^^^
error: Expected expression at line 17:7 (got In 'in')
  --> /tmp/dojo-binary-search-3.almd:17:7
  here: in search(low, high)
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
17 |       in search(low, high)
   |       ^
error[E002]: undefined function 'search'
  --> /tmp/dojo-binary-search-3.almd:14:43
  in call to search()
  here: else if mid_val < target then search(mid + 1, high)
  hint: Check the function name
   |
14 |             else if mid_val < target then search(mid + 1, high)
   |                                           ^^^^^^
error[E002]: undefined function 'search'
  --> /tmp/dojo-binary-search-3.almd:15:18
  in call to search()
  here: else search(low, mid - 1)
  hint: Check the function name
   |
15 |             else search(low, mid - 1)
   |                  ^^^^^^
error[E001]: type mismatch in if branches: expected Option[Int] but got Unit — Option[Int] is the declared return type, and the branch at line 2 produces it
  --> /tmp/dojo-binary-search-3.almd:4:5
  in if branches
  here: {
  hint: Both branches of `if/then/else` must have the same type
  try:
      // an if-arm is a statement (e.g. `x = y` or a bare `let`) — returns Unit.
      // if/else is an *expression*: both arms must produce Option[Int]. Rebind via let instead:
      //   let new_x = if cond then <then-value> else <else-value>
      // Or for loop-like state, use recursion:
      //   fn step(x: Option[Int]) -> Option[Int] = if cond then step(<update>) else x
  |
4 |     {
  |     ^

5 error(s) found
FAILED: /tmp/dojo-binary-search-3.almd
  parse error: `let rec` is OCaml/SML syntax; Almide functions are recursive by default
  parse error: Expected expression at line 17:7 (got In 'in')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-binary-search-3.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
