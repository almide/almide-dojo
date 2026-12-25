# roman-numeral

- **model**: `cf:@cf/meta/llama-3.3-70b-instruct-fp8-fast`
- **state**: `measured`
- **success**: yes
- **retries**: 2
- **category**: pass-retry

## Attempts

### Attempt 1 (FAIL)

```almide
fn to_roman(n: Int) -> String = 
  let values = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
  let symbols = ["M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"]
  let rec loop(n: Int, i: Int, acc: String) -> String = 
    if n == 0 then acc
    else if i >= list.len(values) then acc
    else if n >= list.get(values, i) ?? 0 then 
      loop(n - (list.get(values, i) ?? 0), i, acc + (list.get(symbols, i) ?? ""))
    else loop(n, i + 1, acc)
  in loop(n, 0, "")
```

**Diagnostic:**

```
error: `let rec` is OCaml/SML syntax; Almide functions are recursive by default
  --> /tmp/dojo-roman-numeral-0.almd:4:7
  in let rec
  here: let rec loop(n: Int, i: Int, acc: String) -> String =
  hint: Define recursive functions at top level: `fn name(args) -> ReturnType = body`. Almide has no `let rec` — call the fn directly, including from its own body.
  try:
      fn fact(n: Int) -> Int =
          if n == 0 then 1 else n * fact(n - 1)
  |
4 |   let rec loop(n: Int, i: Int, acc: String) -> String =
  |       ^^^
error: `in` does not start an expression: `let ... in <expr>` is OCaml/Haskell syntax
  --> /tmp/dojo-roman-numeral-0.almd:10:3
  in let ... in
  here: in loop(n, 0, "")
  hint: Almide has no `in`. Bindings are statements — one `let x = expr` per line inside a block `{ ... }` — and the block's last expression is its value. Delete the `in` and keep what follows it as the last line.
  try:
      {
          let x = 1
          let y = 2
          x + y
      }
   |
10 |   in loop(n, 0, "")
   |   ^^

2 error(s) found
FAILED: /tmp/dojo-roman-numeral-0.almd
  parse error: `let rec` is OCaml/SML syntax; Almide functions are recursive by default
  parse error: `in` does not start an expression: `let ... in <expr>` is OCaml/Haskell syntax
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-roman-numeral-0.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (FAIL)

```almide
fn to_roman(n: Int) -> String = 
  let values = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
  let symbols = ["M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"]
  {
    fn loop(n: Int, i: Int, acc: String) -> String = 
      if n == 0 then acc
      else if i >= list.len(values) then acc
      else if n >= list.get(values, i) ?? 0 then 
        loop(n - (list.get(values, i) ?? 0), i, acc + (list.get(symbols, i) ?? ""))
      else loop(n, i + 1, acc)
    loop(n, 0, "")
  }
```

**Diagnostic:**

```
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-roman-numeral-1.almd:5:5
  in nested fn
  here: fn loop(n: Int, i: Int, acc: String) -> String =
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
  |
5 |     fn loop(n: Int, i: Int, acc: String) -> String =
  |     ^^

1 error(s) found
FAILED: /tmp/dojo-roman-numeral-1.almd
  parse error: `fn` cannot be declared inside a function body
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-roman-numeral-1.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 3 (PASS)

```almide
fn loop(n: Int, i: Int, acc: String, values: List[Int], symbols: List[String]) -> String = 
  if n == 0 then acc
  else if i >= list.len(values) then acc
  else if n >= list.get(values, i) ?? 0 then 
    loop(n - (list.get(values, i) ?? 0), i, acc + (list.get(symbols, i) ?? ""), values, symbols)
  else loop(n, i + 1, acc, values, symbols)

fn to_roman(n: Int) -> String = 
  let values = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
  let symbols = ["M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"]
  loop(n, 0, "", values, symbols)
```
