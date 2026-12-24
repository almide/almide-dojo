# roman-numeral

- **model**: `cf:@cf/meta/llama-3.3-70b-instruct-fp8-fast`
- **state**: `measured`
- **success**: no
- **retries**: 3
- **category**: type-error
- **diagnostic code**: `E001`

## Attempts

### Attempt 1 (FAIL)

```almide
fn to_roman(n: Int) -> String = 
  let values = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
  let symbols = ["M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"]
  let pairs = list.zip(values, symbols)
  let rec loop(n: Int, pairs: List[(Int, String)], acc: String) -> String = 
    if n == 0 then acc
    else 
      let (value, symbol) = list.first(pairs) ?? ("", "")
      let count = n / value
      let rest = n % value
      let rest_pairs = list.drop(pairs, 1)
      loop(rest, rest_pairs, acc + string.repeat(symbol, count))
  loop(n, pairs, "")
```

**Diagnostic:**

```
error: `let rec` is OCaml/SML syntax; Almide functions are recursive by default
  --> /tmp/dojo-roman-numeral-0.almd:5:7
  in let rec
  here: let rec loop(n: Int, pairs: List[(Int, String)], acc: String) -> String =
  hint: Define recursive functions at top level: `fn name(args) -> ReturnType = body`. Almide has no `let rec` — call the fn directly, including from its own body.
  try:
      fn fact(n: Int) -> Int =
          if n == 0 then 1 else n * fact(n - 1)
  |
5 |   let rec loop(n: Int, pairs: List[(Int, String)], acc: String) -> String =
  |       ^^^
error: 'let' is not an expression in Almide
  --> /tmp/dojo-roman-numeral-0.almd:8:7
  in let-in
  here: let (value, symbol) = list.first(pairs) ?? ("", "")
  hint: A `let` is a statement, and Almide has no `let ... in`. To bind a temporary where a value is expected, use a block — its last expression is its value: `{ let x = expr; body }`
  try:
      {
          let x = 1
          x + 1
      }
  |
8 |       let (value, symbol) = list.first(pairs) ?? ("", "")
  |       ^^^

2 error(s) found
FAILED: /tmp/dojo-roman-numeral-0.almd
  parse error: `let rec` is OCaml/SML syntax; Almide functions are recursive by default
  parse error: 'let' is not an expression in Almide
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
  let pairs = list.zip(values, symbols)
  fn loop(n: Int, pairs: List[(Int, String)], acc: String) -> String = 
    if n == 0 then acc
    else 
      {
        let first_pair = list.first(pairs) ?? (0, "")
        let (value, symbol) = first_pair
        let count = n / value
        let rest = n % value
        let rest_pairs = list.drop(pairs, 1)
        loop(rest, rest_pairs, acc + string.repeat(symbol, count))
      }
  loop(n, pairs, "")
```

**Diagnostic:**

```
error: 'loop' cannot appear at the top level at line 16:3
  --> /tmp/dojo-roman-numeral-1.almd:16:3
  here: loop(n, pairs, "")
  hint: Almide has no top-level loops. Define a function with 'fn' or 'effect fn'.
   |
16 |   loop(n, pairs, "")
   |   ^
error[E001]: type mismatch in fn 'to_roman': expected String but got Unit
  --> /tmp/dojo-roman-numeral-1.almd:4:32
  in fn 'to_roman'
  here: let pairs = list.zip(values, symbols)
  hint: Fix the expression type or change the expected type
  try:
      // fn body ends with `let pairs = ...` (a statement, returns Unit).
      // Add `pairs` as the trailing expression so the fn returns String:
      //
      //   let pairs = <computation>
      //   pairs                         // <-- add this line
      //
      // Or inline the computation as the tail expression directly.
  |
4 |   let pairs = list.zip(values, symbols)
  |                                ^^^^^^^

2 error(s) found
FAILED: /tmp/dojo-roman-numeral-1.almd
  parse error: 'loop' cannot appear at the top level at line 16:3
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-roman-numeral-1.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 3 (FAIL)

```almide
fn to_roman(n: Int) -> String = 
  let values = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
  let symbols = ["M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"]
  let pairs = list.zip(values, symbols)
  let rec loop(n: Int, pairs: List[(Int, String)], acc: String) -> String = 
    if n == 0 then acc
    else 
      {
        let first_pair = list.first(pairs) ?? (0, "")
        let (value, symbol) = first_pair
        let count = n / value
        let rest = n % value
        let rest_pairs = list.drop(pairs, 1)
        loop(rest, rest_pairs, acc + string.repeat(symbol, count))
      }
  loop(n, pairs, "")
```

**Diagnostic:**

```
error: `let rec` is OCaml/SML syntax; Almide functions are recursive by default
  --> /tmp/dojo-roman-numeral-2.almd:5:7
  in let rec
  here: let rec loop(n: Int, pairs: List[(Int, String)], acc: String) -> String =
  hint: Define recursive functions at top level: `fn name(args) -> ReturnType = body`. Almide has no `let rec` — call the fn directly, including from its own body.
  try:
      fn fact(n: Int) -> Int =
          if n == 0 then 1 else n * fact(n - 1)
  |
5 |   let rec loop(n: Int, pairs: List[(Int, String)], acc: String) -> String =
  |       ^^^

1 error(s) found
FAILED: /tmp/dojo-roman-numeral-2.almd
  parse error: `let rec` is OCaml/SML syntax; Almide functions are recursive by default
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-roman-numeral-2.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 4 (FAIL)

```almide
fn to_roman(n: Int) -> String = 
  let values = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
  let symbols = ["M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"]
  let pairs = list.zip(values, symbols)
  fn loop(n: Int, pairs: List[(Int, String)], acc: String) -> String = 
    if n == 0 then acc
    else 
      {
        let first_pair = list.first(pairs) ?? (0, "")
        let (value, symbol) = first_pair
        let count = n / value
        let rest = n % value
        let rest_pairs = list.drop(pairs, 1)
        loop(rest, rest_pairs, acc + string.repeat(symbol, count))
      }
  loop(n, pairs, "")
```

**Diagnostic:**

```
error: 'loop' cannot appear at the top level at line 16:3
  --> /tmp/dojo-roman-numeral-3.almd:16:3
  here: loop(n, pairs, "")
  hint: Almide has no top-level loops. Define a function with 'fn' or 'effect fn'.
   |
16 |   loop(n, pairs, "")
   |   ^
error[E001]: type mismatch in fn 'to_roman': expected String but got Unit
  --> /tmp/dojo-roman-numeral-3.almd:4:32
  in fn 'to_roman'
  here: let pairs = list.zip(values, symbols)
  hint: Fix the expression type or change the expected type
  try:
      // fn body ends with `let pairs = ...` (a statement, returns Unit).
      // Add `pairs` as the trailing expression so the fn returns String:
      //
      //   let pairs = <computation>
      //   pairs                         // <-- add this line
      //
      // Or inline the computation as the tail expression directly.
  |
4 |   let pairs = list.zip(values, symbols)
  |                                ^^^^^^^

2 error(s) found
FAILED: /tmp/dojo-roman-numeral-3.almd
  parse error: 'loop' cannot appear at the top level at line 16:3
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-roman-numeral-3.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
