# fibonacci

- **model**: `cf:@cf/meta/llama-3.1-8b-instruct`
- **state**: `measured`
- **success**: no
- **retries**: 3
- **category**: unknown

## Attempts

### Attempt 1 (FAIL)

```almide
fn fibonacci(n: Int) -> Int = 
  if n == 0 then 0 else 
  if n == 1 then 1 else 
  int.from_saturating(math.sqrt(float.from(5 * n * n + 4)) - float.from(2 * n)) + 
  int.from_saturating(math.sqrt(float.from(5 * n * n - 4)) - float.from(2 * n))
```

**Diagnostic:**

```
FAILED: /tmp/dojo-fibonacci-0.almd
  test: fibonacci 2 is 1
  at:   /tmp/dojo-fibonacci-0.almd:9
  expected: 1
  found:    0
  test: fibonacci 3 is 2
  at:   /tmp/dojo-fibonacci-0.almd:10
  expected: 2
  found:    1
  test: fibonacci 5 is 5
  at:   /tmp/dojo-fibonacci-0.almd:11
  expected: 5
  found:    2
  test: fibonacci 10 is 55
  at:   /tmp/dojo-fibonacci-0.almd:12
  expected: 55
  found:    4
  test: fibonacci 15 is 610
  at:   /tmp/dojo-fibonacci-0.almd:13
  expected: 610
  found:    6

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (FAIL)

```almide
fn fibonacci(n: Int) -> Int = 
  if n == 0 then 0 else 
  if n == 1 then 1 else 
  let a = int.from_saturating(math.sqrt(float.from(5 * n * n + 4)) - float.from(2 * n))
  let b = int.from_saturating(math.sqrt(float.from(5 * n * n - 4)) - float.from(2 * n))
  a + b
```

**Diagnostic:**

```
error: 'let' is not an expression in Almide
  --> /tmp/dojo-fibonacci-1.almd:4:3
  in let-in
  here: let a = int.from_saturating(math.sqrt(float.from(5 * n * n + 4)) - float.from(2 * n))
  hint: A `let` is a statement, and Almide has no `let ... in`. To bind a temporary where a value is expected, use a block — its last expression is its value: `{ let x = expr; body }`
  try:
      {
          let x = 1
          x + 1
      }
  |
4 |   let a = int.from_saturating(math.sqrt(float.from(5 * n * n + 4)) - float.from(2 * n))
  |   ^^^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 6:3 (got Ident 'a')
  --> /tmp/dojo-fibonacci-1.almd:6:3
  here: a + b
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
  |
6 |   a + b
  |   ^
error[E003]: undefined variable 'n'
  --> /tmp/dojo-fibonacci-1.almd:5:56
  in variable n
  here: let b = int.from_saturating(math.sqrt(float.from(5 * n * n - 4)) - float.from(2 * n))
  hint: Did you mean `b`?
  try:
      b
  |
5 |   let b = int.from_saturating(math.sqrt(float.from(5 * n * n - 4)) - float.from(2 * n))
  |                                                        ^
error[E003]: undefined variable 'n'
  --> /tmp/dojo-fibonacci-1.almd:5:60
  in variable n
  here: let b = int.from_saturating(math.sqrt(float.from(5 * n * n - 4)) - float.from(2 * n))
  hint: Did you mean `b`?
  try:
      b
  |
5 |   let b = int.from_saturating(math.sqrt(float.from(5 * n * n - 4)) - float.from(2 * n))
  |                                                            ^
error[E003]: undefined variable 'n'
  --> /tmp/dojo-fibonacci-1.almd:5:85
  in variable n
  here: let b = int.from_saturating(math.sqrt(float.from(5 * n * n - 4)) - float.from(2 * n))
  hint: Did you mean `b`?
  try:
      b
  |
5 |   let b = int.from_saturating(math.sqrt(float.from(5 * n * n - 4)) - float.from(2 * n))
  |                                                                                     ^

5 error(s) found
FAILED: /tmp/dojo-fibonacci-1.almd
  parse error: 'let' is not an expression in Almide
  parse error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 6:3 (got Ident 'a')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-fibonacci-1.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 3 (FAIL)

```almide
fn fibonacci(n: Int) -> Int = 
  if n == 0 then 0 else 
  if n == 1 then 1 else 
  {
    let a = int.from_saturating(math.sqrt(float.from(5 * n * n + 4)) - float.from(2 * n))
    let b = int.from_saturating(math.sqrt(float.from(5 * n * n - 4)) - float.from(2 * n))
    a + b
  }
```

**Diagnostic:**

```
FAILED: /tmp/dojo-fibonacci-2.almd
  test: fibonacci 2 is 1
  at:   /tmp/dojo-fibonacci-2.almd:12
  expected: 1
  found:    0
  test: fibonacci 3 is 2
  at:   /tmp/dojo-fibonacci-2.almd:13
  expected: 2
  found:    1
  test: fibonacci 5 is 5
  at:   /tmp/dojo-fibonacci-2.almd:14
  expected: 5
  found:    2
  test: fibonacci 10 is 55
  at:   /tmp/dojo-fibonacci-2.almd:15
  expected: 55
  found:    4
  test: fibonacci 15 is 610
  at:   /tmp/dojo-fibonacci-2.almd:16
  expected: 610
  found:    6

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 4 (FAIL)

```almide
fn fibonacci(n: Int) -> Int = 
  if n == 0 then 0 else 
  if n == 1 then 1 else 
  {
    let a = int.from_saturating(math.sqrt(float.from(5 * n * n + 4)) - float.from(2 * n)) + n
    let b = int.from_saturating(math.sqrt(float.from(5 * n * n - 4)) - float.from(2 * n)) + n
    a + b
  }
```

**Diagnostic:**

```
FAILED: /tmp/dojo-fibonacci-3.almd
  test: fibonacci 2 is 1
  at:   /tmp/dojo-fibonacci-3.almd:12
  expected: 1
  found:    4
  test: fibonacci 3 is 2
  at:   /tmp/dojo-fibonacci-3.almd:13
  expected: 2
  found:    7
  test: fibonacci 5 is 5
  at:   /tmp/dojo-fibonacci-3.almd:14
  expected: 5
  found:    12
  test: fibonacci 10 is 55
  at:   /tmp/dojo-fibonacci-3.almd:15
  expected: 55
  found:    24
  test: fibonacci 15 is 610
  at:   /tmp/dojo-fibonacci-3.almd:16
  expected: 610
  found:    36

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
