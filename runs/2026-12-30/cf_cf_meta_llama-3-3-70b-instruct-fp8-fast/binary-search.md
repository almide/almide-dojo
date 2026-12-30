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
  in if len == 0 then none
  else let rec search(low: Int, high: Int) = 
    if low > high then none
    else 
      let mid = (low + high) / 2
      in let mid_val = list.get(xs, mid) ?? -1
      in if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
  in search(0, len - 1)
```

**Diagnostic:**

```
error[E049]: `let ... in <expr>` is OCaml/Haskell syntax
  --> /tmp/dojo-binary-search-0.almd:3:3
  in let ... in
  here: in if len == 0 then none
  hint: In Almide, multiple lets chain by newlines inside a block — no `in` keyword.
  try: delete the highlighted text (machine-applicable — `almide fix` applies it)
  |
3 |   in if len == 0 then none
  |   ^^
error: 'let' is not an expression in Almide
  --> /tmp/dojo-binary-search-0.almd:4:8
  in let-in
  here: else let rec search(low: Int, high: Int) =
  hint: A `let` is a statement, and Almide has no `let ... in`. To bind a temporary where a value is expected, use a block — its last expression is its value: `{ let x = expr; body }`
  try:
      {
          let x = 1
          x + 1
      }
  |
4 |   else let rec search(low: Int, high: Int) =
  |        ^^^
error: `let rec` is OCaml/SML syntax; Almide functions are recursive by default
  --> /tmp/dojo-binary-search-0.almd:4:12
  in let rec
  here: else let rec search(low: Int, high: Int) =
  hint: Define recursive functions at top level: `fn name(args) -> ReturnType = body`. Almide has no `let rec` — call the fn directly, including from its own body.
  try:
      fn fact(n: Int) -> Int =
          if n == 0 then 1 else n * fact(n - 1)
  |
4 |   else let rec search(low: Int, high: Int) =
  |            ^^^
error: 'let' is not an expression in Almide
  --> /tmp/dojo-binary-search-0.almd:7:7
  in let-in
  here: let mid = (low + high) / 2
  hint: A `let` is a statement, and Almide has no `let ... in`. To bind a temporary where a value is expected, use a block — its last expression is its value: `{ let x = expr; body }`
  try:
      {
          let mid = (low + high) / 2
          let mid_val = list.get(xs, mid) ?? -1
          in if mid_val == target then some(mid)
          else if mid_val < target then search(mid + 1, high)
          else search(low, mid - 1)
      }
  |
7 |       let mid = (low + high) / 2
  |       ^^^
error: 'let' is not an expression in Almide
  --> /tmp/dojo-binary-search-0.almd:8:10
  in let-in
  here: in let mid_val = list.get(xs, mid) ?? -1
  hint: A `let` is a statement, and Almide has no `let ... in`. To bind a temporary where a value is expected, use a block — its last expression is its value: `{ let x = expr; body }`
  try:
      {
          let mid_val = list.get(xs, mid) ?? -1
          if mid_val == target then some(mid)
          else if mid_val < target then search(mid + 1, high)
          else search(low, mid - 1)
      }
  |
8 |       in let mid_val = list.get(xs, mid) ?? -1
  |          ^^^
error: `in` does not start an expression: `let ... in <expr>` is OCaml/Haskell syntax
  --> /tmp/dojo-binary-search-0.almd:12:3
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
12 |   in search(0, len - 1)
   |   ^^

6 error(s) found
FAILED: /tmp/dojo-binary-search-0.almd
  parse error: `let ... in <expr>` is OCaml/Haskell syntax
  parse error: 'let' is not an expression in Almide
  parse error: `let rec` is OCaml/SML syntax; Almide functions are recursive by default
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-binary-search-0.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (FAIL)

```almide
fn binary_search(xs: List[Int], target: Int) -> Option[Int] = 
  let len = list.len(xs)
  let search = (low: Int, high: Int) => 
    if low > high then none
    else 
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? -1
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
  if len == 0 then none
  else search(0, len - 1)
```

**Diagnostic:**

```
error: 'let' is not an expression in Almide
  --> /tmp/dojo-binary-search-1.almd:6:7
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
    {
      let search = (low: Int, high: Int) => 
        if low > high then none
        else 
          {
            let mid = (low + high) / 2
            let mid_val = list.get(xs, mid) ?? -1
            if mid_val == target then some(mid)
            else if mid_val < target then search(mid + 1, high)
            else search(low, mid - 1)
          }
      if len == 0 then none
      else search(0, len - 1)
    }
  }
```

**Diagnostic:**

```
error[E002]: undefined function 'search'
  --> /tmp/dojo-binary-search-2.almd:12:43
  in call to search()
  here: else if mid_val < target then search(mid + 1, high)
  hint: `search` is the lambda this `let` is still binding, and a lambda cannot call itself. Move it to a top-level `fn search(...) -> ... = ...`, and pass what it captured as parameters
   |
12 |             else if mid_val < target then search(mid + 1, high)
   |                                           ^^^^^^
error[E002]: undefined function 'search'
  --> /tmp/dojo-binary-search-2.almd:13:18
  in call to search()
  here: else search(low, mid - 1)
  hint: `search` is the lambda this `let` is still binding, and a lambda cannot call itself. Move it to a top-level `fn search(...) -> ... = ...`, and pass what it captured as parameters
   |
13 |             else search(low, mid - 1)
   |                  ^^^^^^

2 error(s) found
FAILED: /tmp/dojo-binary-search-2.almd
Compile error for /tmp/dojo-binary-search-2.almd:
compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 4 (PASS)

```almide
fn search(xs: List[Int], target: Int, low: Int, high: Int) -> Option[Int] = 
  if low > high then none
  else 
    {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? -1
      if mid_val == target then some(mid)
      else if mid_val < target then search(xs, target, mid + 1, high)
      else search(xs, target, low, mid - 1)
    }

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = 
  if list.len(xs) == 0 then none
  else search(xs, target, 0, list.len(xs) - 1)
```
