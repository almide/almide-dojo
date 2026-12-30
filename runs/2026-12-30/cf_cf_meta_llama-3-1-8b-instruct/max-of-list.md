# max-of-list

- **model**: `cf:@cf/meta/llama-3.1-8b-instruct`
- **state**: `measured`
- **success**: no
- **retries**: 3
- **category**: type-error
- **diagnostic code**: `E005`

## Attempts

### Attempt 1 (FAIL)

```almide
fn max_of_list(xs: List[Int]) -> Option[Int] = 
  if list.is_empty(xs) then none 
  else 
    let max = list.fold(xs, int.min_value, (acc, x) => 
      if x > acc then x else acc
    ) 
    some(max)
```

**Diagnostic:**

```
error: 'let' is not an expression in Almide
  --> /tmp/dojo-max-of-list-0.almd:4:5
  in let-in
  here: let max = list.fold(xs, int.min_value, (acc, x) =>
  hint: A `let` is a statement, and Almide has no `let ... in`. To bind a temporary where a value is expected, use a block — its last expression is its value: `{ let x = expr; body }`
  try:
      {
          let x = 1
          x + 1
      }
  |
4 |     let max = list.fold(xs, int.min_value, (acc, x) =>
  |     ^^^
error: this indented line is not part of `fn max_of_list`: a body without braces is a single expression
  --> /tmp/dojo-max-of-list-0.almd:7:5
  in fn body
  here: some(max)
  hint: `fn max_of_list` ends after its first expression (line 6), so line 7 is read as a new top-level declaration. To run several statements, wrap the body in braces:
  try:
      fn max_of_list(xs: List[Int]) -> Option[Int] = {
        if list.is_empty(xs) then none
        else
          let max = list.fold(xs, int.min_value, (acc, x) =>
            if x > acc then x else acc
          )
          some(max)
      }
  |
1 | fn max_of_list(xs: List[Int]) -> Option[Int] =
  | ------------- declared here
...
7 |     some(max)
  |     ^^^^

2 error(s) found
FAILED: /tmp/dojo-max-of-list-0.almd
  parse error: 'let' is not an expression in Almide
  parse error: this indented line is not part of `fn max_of_list`: a body without braces is a single expression
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-max-of-list-0.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (FAIL)

```almide
fn max_of_list(xs: List[Int]) -> Option[Int] = {
  if list.is_empty(xs) then none
  else {
    let max = list.fold(xs, int.min_value, (acc, x) =>
      if x > acc then x else acc
    )
    some(max)
  }
}
```

**Diagnostic:**

```
error[E005]: argument 'f' expects fn(fn() -> Int, Int) -> fn() -> Int but got fn(fn() -> Int, Int) -> Int
  --> /tmp/dojo-max-of-list-1.almd:4:44
  in call to list.fold()
  here: let max = list.fold(xs, int.min_value, (acc, x) =>
  hint: Fix the argument type
  |
4 |     let max = list.fold(xs, int.min_value, (acc, x) =>
  |                                            ^
error[E001]: type mismatch in if branches: expected Int but got fn() -> Int — the `then` branch at line 5 fixed the type to Int
  --> /tmp/dojo-max-of-list-1.almd:5:30
  in if branches
  here: if x > acc then x else acc
  hint: This names a FUNCTION and the position expects what CALLING it produces — the call was never made. Add the parentheses.
  |
5 |       if x > acc then x else acc
  |                              ^^^
error[E001]: type mismatch in fn 'max_of_list': expected Option[Int] but got Option[fn() -> Int]
  --> /tmp/dojo-max-of-list-1.almd:2:29
  in fn 'max_of_list'
  here: if list.is_empty(xs) then none
  hint: Fix the expression type or change the expected type
  |
2 |   if list.is_empty(xs) then none
  |                             ^^^^
error[E037]: operator '>' compares Int with fn() -> Int
  at line 5
  in operator >
  here: if x > acc then x else acc
  hint: A comparison relates two values of the same type, and nothing converts one side implicitly — convert one side explicitly (`int.to_string(n)`, `int.parse(s)`, `float.from(n)`, `<type>.from(x)` for a sized width), or compare the parts you mean
  |
5 |       if x > acc then x else acc
  |          ^

4 error(s) found
FAILED: /tmp/dojo-max-of-list-1.almd
Compile error for /tmp/dojo-max-of-list-1.almd:
compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 3 (FAIL)

```almide
fn max_of_list(xs: List[Int]) -> Option[Int] = {
  if list.is_empty(xs) then none
  else {
    let max = list.fold(xs, int.min_value, (acc, x) =>
      if x > acc then x else acc
    )
    some(max)
  }
}
```

**Diagnostic:**

```
error[E005]: argument 'f' expects fn(fn() -> Int, Int) -> fn() -> Int but got fn(fn() -> Int, Int) -> Int
  --> /tmp/dojo-max-of-list-2.almd:4:44
  in call to list.fold()
  here: let max = list.fold(xs, int.min_value, (acc, x) =>
  hint: Fix the argument type
  |
4 |     let max = list.fold(xs, int.min_value, (acc, x) =>
  |                                            ^
error[E001]: type mismatch in if branches: expected Int but got fn() -> Int — the `then` branch at line 5 fixed the type to Int
  --> /tmp/dojo-max-of-list-2.almd:5:30
  in if branches
  here: if x > acc then x else acc
  hint: This names a FUNCTION and the position expects what CALLING it produces — the call was never made. Add the parentheses.
  |
5 |       if x > acc then x else acc
  |                              ^^^
error[E001]: type mismatch in fn 'max_of_list': expected Option[Int] but got Option[fn() -> Int]
  --> /tmp/dojo-max-of-list-2.almd:2:29
  in fn 'max_of_list'
  here: if list.is_empty(xs) then none
  hint: Fix the expression type or change the expected type
  |
2 |   if list.is_empty(xs) then none
  |                             ^^^^
error[E037]: operator '>' compares Int with fn() -> Int
  at line 5
  in operator >
  here: if x > acc then x else acc
  hint: A comparison relates two values of the same type, and nothing converts one side implicitly — convert one side explicitly (`int.to_string(n)`, `int.parse(s)`, `float.from(n)`, `<type>.from(x)` for a sized width), or compare the parts you mean
  |
5 |       if x > acc then x else acc
  |          ^

4 error(s) found
FAILED: /tmp/dojo-max-of-list-2.almd
Compile error for /tmp/dojo-max-of-list-2.almd:
compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 4 (FAIL)

```almide
fn max_of_list(xs: List[Int]) -> Option[Int] = {
  if list.is_empty(xs) then none
  else {
    let max = list.fold(xs, int.min_value, (acc, x) =>
      if x > acc then x else acc
    )
    some(max)
  }
}
```

**Diagnostic:**

```
error[E005]: argument 'f' expects fn(fn() -> Int, Int) -> fn() -> Int but got fn(fn() -> Int, Int) -> Int
  --> /tmp/dojo-max-of-list-3.almd:4:44
  in call to list.fold()
  here: let max = list.fold(xs, int.min_value, (acc, x) =>
  hint: Fix the argument type
  |
4 |     let max = list.fold(xs, int.min_value, (acc, x) =>
  |                                            ^
error[E001]: type mismatch in if branches: expected Int but got fn() -> Int — the `then` branch at line 5 fixed the type to Int
  --> /tmp/dojo-max-of-list-3.almd:5:30
  in if branches
  here: if x > acc then x else acc
  hint: This names a FUNCTION and the position expects what CALLING it produces — the call was never made. Add the parentheses.
  |
5 |       if x > acc then x else acc
  |                              ^^^
error[E001]: type mismatch in fn 'max_of_list': expected Option[Int] but got Option[fn() -> Int]
  --> /tmp/dojo-max-of-list-3.almd:2:29
  in fn 'max_of_list'
  here: if list.is_empty(xs) then none
  hint: Fix the expression type or change the expected type
  |
2 |   if list.is_empty(xs) then none
  |                             ^^^^
error[E037]: operator '>' compares Int with fn() -> Int
  at line 5
  in operator >
  here: if x > acc then x else acc
  hint: A comparison relates two values of the same type, and nothing converts one side implicitly — convert one side explicitly (`int.to_string(n)`, `int.parse(s)`, `float.from(n)`, `<type>.from(x)` for a sized width), or compare the parts you mean
  |
5 |       if x > acc then x else acc
  |          ^

4 error(s) found
FAILED: /tmp/dojo-max-of-list-3.almd
Compile error for /tmp/dojo-max-of-list-3.almd:
compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
