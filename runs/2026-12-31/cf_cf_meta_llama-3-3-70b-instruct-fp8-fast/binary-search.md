# binary-search

- **model**: `cf:@cf/meta/llama-3.3-70b-instruct-fp8-fast`
- **state**: `measured`
- **success**: yes
- **retries**: 2
- **category**: pass-retry

## Attempts

### Attempt 1 (FAIL)

```almide
fn binary_search(xs: List[Int], target: Int) -> Option[Int] = 
  let len = list.len(xs)
  let low = 0
  let high = len - 1
in
  if len == 0 then none
  else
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
error[E049]: `let ... in <expr>` is OCaml/Haskell syntax
  --> /tmp/dojo-binary-search-0.almd:5:1
  in let ... in
  here: in
  hint: In Almide, multiple lets chain by newlines inside a block — no `in` keyword.
  try: delete the highlighted text (machine-applicable — `almide fix` applies it)
  |
5 | in
  | ^^
error: 'let' is not an expression in Almide
  --> /tmp/dojo-binary-search-0.almd:8:5
  in let-in
  here: let rec search(low: Int, high: Int) =
  hint: A `let` is a statement, and Almide has no `let ... in`. To bind a temporary where a value is expected, use a block — its last expression is its value: `{ let x = expr; body }`
  try:
      {
          let x = 1
          x + 1
      }
  |
8 |     let rec search(low: Int, high: Int) =
  |     ^^^
error: `let rec` is OCaml/SML syntax; Almide functions are recursive by default
  --> /tmp/dojo-binary-search-0.almd:8:9
  in let rec
  here: let rec search(low: Int, high: Int) =
  hint: Define recursive functions at top level: `fn name(args) -> ReturnType = body`. Almide has no `let rec` — call the fn directly, including from its own body.
  try:
      fn fact(n: Int) -> Int =
          if n == 0 then 1 else n * fact(n - 1)
  |
8 |     let rec search(low: Int, high: Int) =
  |         ^^^
error: 'let' is not an expression in Almide
  --> /tmp/dojo-binary-search-0.almd:11:9
  in let-in
  here: let mid = (low + high) / 2
  hint: A `let` is a statement, and Almide has no `let ... in`. To bind a temporary where a value is expected, use a block — its last expression is its value: `{ let x = expr; body }`
  try:
      {
          let x = 1
          x + 1
      }
   |
11 |         let mid = (low + high) / 2
   |         ^^^
error: `in` does not start an expression: `let ... in <expr>` is OCaml/Haskell syntax
  --> /tmp/dojo-binary-search-0.almd:16:5
  in let ... in
  here: in search(low, high)
  hint: Almide has no `in`. Bindings are statements — one `let x = expr` per line inside a block `{ ... }` — and the block's last expression is its value. Delete the `in` and keep what follows it as the last line.
  try:
      {
          let x = 1
          let y = 2
          x + y
      }
   |
16 |     in search(low, high)
   |     ^^

5 error(s) found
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
  let low = 0
  let high = len - 1
  if len == 0 then none
  else 
    {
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
      search(low, high)
    }
```

**Diagnostic:**

```
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-1.almd:8:7
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] =
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
  |
8 |       fn search(low: Int, high: Int) -> Option[Int] =
  |       ^^

1 error(s) found
FAILED: /tmp/dojo-binary-search-1.almd
  parse error: `fn` cannot be declared inside a function body
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-binary-search-1.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 3 (PASS)

```almide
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

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = 
  let len = list.len(xs)
  if len == 0 then none
  else search(0, len - 1, xs, target)
```
