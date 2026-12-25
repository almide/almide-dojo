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
  let len = list.len(xs)
  let rec search(low: Int, high: Int) = 
    if low > high then none
    else 
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? -1
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
  in search(0, len - 1)
```

**Diagnostic:**

```
error: `let rec` is OCaml/SML syntax; Almide functions are recursive by default
  --> /tmp/dojo-binary-search-0.almd:3:7
  in let rec
  here: let rec search(low: Int, high: Int) =
  hint: Define recursive functions at top level: `fn name(args) -> ReturnType = body`. Almide has no `let rec` — call the fn directly, including from its own body.
  try:
      fn fact(n: Int) -> Int =
          if n == 0 then 1 else n * fact(n - 1)
  |
3 |   let rec search(low: Int, high: Int) =
  |       ^^^
error: 'let' is not an expression in Almide
  --> /tmp/dojo-binary-search-0.almd:6:7
  in let-in
  here: let mid = (low + high) / 2
  hint: A `let` is a statement, and Almide has no `let ... in`. To bind a temporary where a value is expected, use a block — its last expression is its value: `{ let x = expr; body }`
  try:
      {
          let x = 1
          x + 1
      }
  |
6 |       let mid = (low + high) / 2
  |       ^^^
error: `in` does not start an expression: `let ... in <expr>` is OCaml/Haskell syntax
  --> /tmp/dojo-binary-search-0.almd:11:3
  in let ... in
  here: in search(0, len - 1)
  hint: Almide has no `in`. Bindings are statements — one `let x = expr` per line inside a block `{ ... }` — and the block's last expression is its value. Delete the `in` and keep what follows it as the last line.
  try:
      {
          let x = 1
          let y = 2
          x + y
      }
   |
11 |   in search(0, len - 1)
   |   ^^

3 error(s) found
FAILED: /tmp/dojo-binary-search-0.almd
  parse error: `let rec` is OCaml/SML syntax; Almide functions are recursive by default
  parse error: 'let' is not an expression in Almide
  parse error: `in` does not start an expression: `let ... in <expr>` is OCaml/Haskell syntax
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-binary-search-0.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (FAIL)

```almide
fn binary_search(xs: List[Int], target: Int) -> Option[Int] = 
  let len = list.len(xs)
  fn search(low: Int, high: Int) -> Option[Int] = 
    if low > high then none
    else 
      {
        let mid = (low + high) / 2
        let mid_val = list.get(xs, mid) ?? -1
        if mid_val == target then some(mid)
        else if mid_val < target then search(mid + 1, high)
        else search(low, mid - 1)
      }
  search(0, len - 1)
```

**Diagnostic:**

```
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 13:3 (got Ident 'search')
  --> /tmp/dojo-binary-search-1.almd:13:3
  here: search(0, len - 1)
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
13 |   search(0, len - 1)
   |   ^
error[E003]: undefined variable 'xs'
  --> /tmp/dojo-binary-search-1.almd:8:32
  in variable xs
  here: let mid_val = list.get(xs, mid) ?? -1
  hint: Check the variable name
  |
8 |         let mid_val = list.get(xs, mid) ?? -1
  |                                ^^
error[E003]: undefined variable 'target'
  --> /tmp/dojo-binary-search-1.almd:9:23
  in variable target
  here: if mid_val == target then some(mid)
  hint: Check the variable name
  |
9 |         if mid_val == target then some(mid)
  |                       ^^^^^^
error[E003]: undefined variable 'target'
  --> /tmp/dojo-binary-search-1.almd:10:27
  in variable target
  here: else if mid_val < target then search(mid + 1, high)
  hint: Check the variable name
   |
10 |         else if mid_val < target then search(mid + 1, high)
   |                           ^^^^^^
error[E001]: type mismatch in fn 'binary_search': expected Option[Int] but got Unit
  --> /tmp/dojo-binary-search-1.almd:2:22
  in fn 'binary_search'
  here: let len = list.len(xs)
  hint: Fix the expression type or change the expected type
  try:
      // fn body ends with `let len = ...` (a statement, returns Unit).
      // Add `len` as the trailing expression so the fn returns Option[Int]:
      //
      //   let len = <computation>
      //   len                         // <-- add this line
      //
      // Or inline the computation as the tail expression directly.
  |
2 |   let len = list.len(xs)
  |                      ^^

5 error(s) found
FAILED: /tmp/dojo-binary-search-1.almd
  parse error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 13:3 (got Ident 'search')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-binary-search-1.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 3 (FAIL)

```almide
fn binary_search(xs: List[Int], target: Int) -> Option[Int] = 
  let len = list.len(xs)
  in
  fn search(low: Int, high: Int, xs: List[Int], target: Int) -> Option[Int] = 
    if low > high then none
    else 
      {
        let mid = (low + high) / 2
        let mid_val = list.get(xs, mid) ?? -1
        if mid_val == target then some(mid)
        else if mid_val < target then search(mid + 1, high, xs, target)
        else search(low, mid - 1, xs, target)
      }
  in search(0, len - 1, xs, target)
```

**Diagnostic:**

```
error[E049]: `let ... in <expr>` is OCaml/Haskell syntax
  --> /tmp/dojo-binary-search-2.almd:3:3
  in let ... in
  here: in
  hint: In Almide, multiple lets chain by newlines inside a block — no `in` keyword.
  try: delete the highlighted text (machine-applicable — `almide fix` applies it)
  |
3 |   in
  |   ^^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 14:3 (got In 'in')
  --> /tmp/dojo-binary-search-2.almd:14:3
  here: in search(0, len - 1, xs, target)
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
14 |   in search(0, len - 1, xs, target)
   |   ^

2 error(s) found
FAILED: /tmp/dojo-binary-search-2.almd
  parse error: `let ... in <expr>` is OCaml/Haskell syntax
  parse error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 14:3 (got In 'in')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-binary-search-2.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 4 (FAIL)

```almide
fn binary_search(xs: List[Int], target: Int) -> Option[Int] = 
  let len = list.len(xs)
  let search = (low: Int, high: Int, xs: List[Int], target: Int) -> Option[Int] = 
    if low > high then none
    else 
      {
        let mid = (low + high) / 2
        let mid_val = list.get(xs, mid) ?? -1
        if mid_val == target then some(mid)
        else if mid_val < target then search(mid + 1, high, xs, target)
        else search(low, mid - 1, xs, target)
      }
  in search(0, len - 1, xs, target)
```

**Diagnostic:**

```
error: Expected ')' to close type-ascribed expression opened at line 3:16
  --> /tmp/dojo-binary-search-3.almd:3:25
  here: let search = (low: Int, high: Int, xs: List[Int], target: Int) -> Option[Int] =
  hint: Add ')' or check for a missing delimiter inside the type-ascribed expression
  |
3 |   let search = (low: Int, high: Int, xs: List[Int], target: Int) -> Option[Int] =
  |                --------------- '(' opened here
  |
3 |   let search = (low: Int, high: Int, xs: List[Int], target: Int) -> Option[Int] =
  |                         ^
error: `in` does not start an expression: `let ... in <expr>` is OCaml/Haskell syntax
  --> /tmp/dojo-binary-search-3.almd:13:3
  in let ... in
  here: in search(0, len - 1, xs, target)
  hint: Almide has no `in`. Bindings are statements — one `let x = expr` per line inside a block `{ ... }` — and the block's last expression is its value. Delete the `in` and keep what follows it as the last line.
  try:
      {
          let x = 1
          let y = 2
          x + y
      }
   |
13 |   in search(0, len - 1, xs, target)
   |   ^^

2 error(s) found
FAILED: /tmp/dojo-binary-search-3.almd
  parse error: Expected ')' to close type-ascribed expression opened at line 3:16
  parse error: `in` does not start an expression: `let ... in <expr>` is OCaml/Haskell syntax
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-binary-search-3.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
