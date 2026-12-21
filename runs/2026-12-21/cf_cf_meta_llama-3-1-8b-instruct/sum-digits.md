# sum-digits

- **model**: `cf:@cf/meta/llama-3.1-8b-instruct`
- **state**: `measured`
- **success**: no
- **retries**: 3
- **category**: unknown

## Attempts

### Attempt 1 (FAIL)

```almide
fn sum_digits(n: Int) -> Int = 
  let sum = 
    if n == 0 then 0 
    else 
      let digit = n % 10 
      digit + sum_digits(n / 10) 
  in 
    sum
```

**Diagnostic:**

```
error: 'let' is not an expression in Almide
  --> /tmp/dojo-sum-digits-0.almd:5:7
  in let-in
  here: let digit = n % 10
  hint: A `let` is a statement, and Almide has no `let ... in`. To bind a temporary where a value is expected, use a block — its last expression is its value: `{ let x = expr; body }`
  try:
      {
          let x = 1
          x + 1
      }
  |
5 |       let digit = n % 10
  |       ^^^
error: `in` does not start an expression: `let ... in <expr>` is OCaml/Haskell syntax
  --> /tmp/dojo-sum-digits-0.almd:7:3
  in let ... in
  here: in
  hint: Almide has no `in`. Bindings are statements — one `let x = expr` per line inside a block `{ ... }` — and the block's last expression is its value. Delete the `in` and keep what follows it as the last line.
  try:
      {
          let x = 1
          let y = 2
          x + y
      }
  |
7 |   in
  |   ^^

2 error(s) found
FAILED: /tmp/dojo-sum-digits-0.almd
  parse error: 'let' is not an expression in Almide
  parse error: `in` does not start an expression: `let ... in <expr>` is OCaml/Haskell syntax
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-sum-digits-0.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (FAIL)

```almide
fn sum_digits(n: Int) -> Int = 
  let digit = n % 10
  digit + sum_digits(int.abs(n) / 10)
```

**Diagnostic:**

```
FAILED: /tmp/dojo-sum-digits-1.almd

running 7 tests
test tests::__test_almd_0000_sum_digits_0 ... 
thread 'tests::__test_almd_0000_sum_digits_0' (3960) has overflowed its stack
fatal runtime error: stack overflow, aborting

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 3 (FAIL)

```almide
fn sum_digits(n: Int) -> Int = 
  if n == 0 then 0 else 
    let digit = n % 10
    digit + sum_digits(int.abs(n) / 10)
```

**Diagnostic:**

```
error: 'let' is not an expression in Almide
  --> /tmp/dojo-sum-digits-2.almd:3:5
  in let-in
  here: let digit = n % 10
  hint: A `let` is a statement, and Almide has no `let ... in`. To bind a temporary where a value is expected, use a block — its last expression is its value: `{ let x = expr; body }`
  try:
      {
          let x = 1
          x + 1
      }
  |
3 |     let digit = n % 10
  |     ^^^
error: this indented line is not part of `fn sum_digits`: a body without braces is a single expression
  --> /tmp/dojo-sum-digits-2.almd:4:5
  in fn body
  here: digit + sum_digits(int.abs(n) / 10)
  hint: `fn sum_digits` ends after its first expression (line 3), so line 4 is read as a new top-level declaration. To run several statements, wrap the body in braces:
  try:
      fn sum_digits(n: Int) -> Int = {
        if n == 0 then 0 else
          let digit = n % 10
          digit + sum_digits(int.abs(n) / 10)
      }
  |
1 | fn sum_digits(n: Int) -> Int =
  | ------------- declared here
...
4 |     digit + sum_digits(int.abs(n) / 10)
  |     ^^^^^

2 error(s) found
FAILED: /tmp/dojo-sum-digits-2.almd
  parse error: 'let' is not an expression in Almide
  parse error: this indented line is not part of `fn sum_digits`: a body without braces is a single expression
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-sum-digits-2.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 4 (FAIL)

```almide
fn sum_digits(n: Int) -> Int = 
  if n == 0 then 0 else 
  {
    let digit = n % 10
    digit + sum_digits(int.abs(n) / 10)
  }
```

**Diagnostic:**

```
FAILED: /tmp/dojo-sum-digits-3.almd
  test: sum_digits negative
  at:   /tmp/dojo-sum-digits-3.almd:12
  expected: 6
  found:    2

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
