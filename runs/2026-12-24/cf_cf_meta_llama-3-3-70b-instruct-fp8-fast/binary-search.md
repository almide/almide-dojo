# binary-search

- **model**: `cf:@cf/meta/llama-3.3-70b-instruct-fp8-fast`
- **state**: `measured`
- **success**: yes
- **retries**: 3
- **category**: pass-retry

## Attempts

### Attempt 1 (FAIL)

```almide
fn binary_search(xs: List[Int], target: Int) -> Option[Int] = 
  let len = list.len(xs)
  let low = 0
  let high = len - 1
in
  while low <= high do
    let mid = (low + high) / 2
    let mid_val = list.get(xs, mid) ?? -1
    if mid_val == target then
      some(mid)
    else if mid_val < target then
      low = mid + 1
    else
      high = mid - 1
  else
    none
```

**Diagnostic:**

```
error[E049]: `let ... in <expr>` is OCaml/Haskell syntax
  --> /tmp/dojo-binary-search-0.almd:5:1
  in let ... in
  here: in
  hint: In Almide, multiple lets chain by newlines inside a block — no `in` keyword.
  try: delete the highlighted text (machine-applicable — `almide fix` applies it)
  |
5 | in
  | ^^
error: `while ... do ... done` is Pascal/Ruby syntax
  --> /tmp/dojo-binary-search-0.almd:6:21
  in while body
  here: while low <= high do
  hint: Almide uses `while cond { ... }` (curly braces). But `while` requires a `var` accumulator — pure/effect fns usually want recursion instead.
  try:
      // Almide `while` needs braces (not `do ... done`):
      var i = 0
      while cond(i) { i = i + 1 }
      
      // For pure fn, prefer recursion over `var` + while:
      fn loop(i: Int, acc: T) -> T =
      if !cond(i) then acc else loop(i + 1, next(acc, i))
  |
6 |   while low <= high do
  |                     ^^
error: `do` blocks have been removed — use `while` for loops or remove `do` from effect fn bodies (line 6)
  --> /tmp/dojo-binary-search-0.almd
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
error: Expected expression at line 15:3 (got Else 'else')
  --> /tmp/dojo-binary-search-0.almd:15:3
  here: else
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
15 |   else
   |   ^

4 error(s) found
FAILED: /tmp/dojo-binary-search-0.almd
  parse error: `let ... in <expr>` is OCaml/Haskell syntax
  parse error: `while ... do ... done` is Pascal/Ruby syntax
  parse error: `do` blocks have been removed — use `while` for loops or remove `do` from effect fn bodies (line 6)
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-binary-search-0.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (FAIL)

```almide
fn binary_search(xs: List[Int], target: Int) -> Option[Int] =
  let len = list.len(xs)
  let low = 0
  let high = len - 1
  if low > high then none
  else
    let mid = (low + high) / 2
    let mid_val = list.get(xs, mid) ?? -1
    if mid_val == target then some(mid)
    else if mid_val < target then binary_search(list.drop(xs, mid + 1), target) |> (x) => x.map((mid + 1) + _)
    else binary_search(list.take(xs, mid), target)
```

**Diagnostic:**

```
error: 'let' is not an expression in Almide
  --> /tmp/dojo-binary-search-1.almd:7:5
  in let-in
  here: let mid = (low + high) / 2
  hint: A `let` is a statement, and Almide has no `let ... in`. To bind a temporary where a value is expected, use a block — its last expression is its value: `{ let x = expr; body }`
  try:
      {
          let x = 1
          x + 1
      }
  |
7 |     let mid = (low + high) / 2
  |     ^^^

1 error(s) found
FAILED: /tmp/dojo-binary-search-1.almd
  parse error: 'let' is not an expression in Almide
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-binary-search-1.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 3 (FAIL)

```almide
fn binary_search(xs: List[Int], target: Int) -> Option[Int] = 
  {
    let len = list.len(xs)
    let low = 0
    let high = len - 1
    if low > high then none
    else
      {
        let mid = (low + high) / 2
        let mid_val = list.get(xs, mid) ?? -1
        if mid_val == target then some(mid)
        else if mid_val < target then 
          {
            let rest = list.drop(xs, mid + 1)
            let idx = binary_search(rest, target)
            idx.map((mid + 1) + _)
          }
        else binary_search(list.take(xs, mid), target)
      }
  }
```

**Diagnostic:**

```
error[E005]: argument 'f' expects fn(Int) -> B but got Int
  --> /tmp/dojo-binary-search-2.almd:16:13
  in call to option.map()
  here: idx.map((mid + 1) + _)
  hint: Fix the argument type
   |
16 |             idx.map((mid + 1) + _)
   |             ^^^

1 error(s) found
FAILED: /tmp/dojo-binary-search-2.almd
Compile error for /tmp/dojo-binary-search-2.almd:
compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 4 (PASS)

```almide
fn binary_search(xs: List[Int], target: Int) -> Option[Int] = 
  {
    let len = list.len(xs)
    let low = 0
    let high = len - 1
    if low > high then none
    else
      {
        let mid = (low + high) / 2
        let mid_val = list.get(xs, mid) ?? -1
        if mid_val == target then some(mid)
        else if mid_val < target then 
          {
            let rest = list.drop(xs, mid + 1)
            let idx = binary_search(rest, target)
            idx.map((x) => mid + 1 + x)
          }
        else binary_search(list.take(xs, mid), target)
      }
  }
```
