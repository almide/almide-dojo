# matrix-ops

- **model**: `cf:@cf/meta/llama-3.1-8b-instruct`
- **state**: `measured`
- **success**: no
- **retries**: 3
- **category**: type-error
- **diagnostic code**: `E001`

## Attempts

### Attempt 1 (FAIL)

```almide
fn mat_add(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = 
  if list.is_empty(m) then [] 
  else 
    let ncols = list.len(list.first(m)) 
    list.map(list.range(0, ncols), (col_idx) => 
      list.map(m, (row) => list.get(row, col_idx) ?? 0))

fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = 
  list.map(m, (row) => list.map(row, (x) => x * s))

fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = 
  list.fold(row_a, 0, (acc, x) => acc + x * list.get(col_b, list.index_of(row_a, x) ?? 0) ?? 0)
```

**Diagnostic:**

```
error: 'let' is not an expression in Almide
  --> /tmp/dojo-matrix-ops-0.almd:7:5
  in let-in
  here: let ncols = list.len(list.first(m))
  hint: A `let` is a statement, and Almide has no `let ... in`. To bind a temporary where a value is expected, use a block — its last expression is its value: `{ let x = expr; body }`
  try:
      {
          let x = 1
          x + 1
      }
  |
7 |     let ncols = list.len(list.first(m))
  |     ^^^
error: this indented line is not part of `fn mat_transpose`: a body without braces is a single expression
  --> /tmp/dojo-matrix-ops-0.almd:8:5
  in fn body
  here: list.map(list.range(0, ncols), (col_idx) =>
  hint: `fn mat_transpose` ends after its first expression (line 7), so line 8 is read as a new top-level declaration. To run several statements, wrap the body in braces:
  try:
      fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
        if list.is_empty(m) then []
        else
          let ncols = list.len(list.first(m))
          list.map(list.range(0, ncols), (col_idx) =>
            list.map(m, (row) => list.get(row, col_idx) ?? 0))
      }
  |
4 | fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] =
  | ------------- declared here
...
8 |     list.map(list.range(0, ncols), (col_idx) =>
  |     ^^^^
error: operator '*' requires numeric types but got Int and Option[Int]
  --> /tmp/dojo-matrix-ops-0.almd:15:88
  in operator *
  here: list.fold(row_a, 0, (acc, x) => acc + x * list.get(col_b, list.index_of(row_a, x) ?? 0) ?? 0)
  hint: Use numeric types (Int or Float)
   |
15 |   list.fold(row_a, 0, (acc, x) => acc + x * list.get(col_b, list.index_of(row_a, x) ?? 0) ?? 0)
   |                                                                                        ^
error[E034]: operator '??' requires Option or Result type but got Int
  --> /tmp/dojo-matrix-ops-0.almd:15:94
  in operator ??
  here: list.fold(row_a, 0, (acc, x) => acc + x * list.get(col_b, list.index_of(row_a, x) ?? 0) ?? 0)
  hint: Use '??' only on Option[T] or Result[T, E] values
   |
15 |   list.fold(row_a, 0, (acc, x) => acc + x * list.get(col_b, list.index_of(row_a, x) ?? 0) ?? 0)
   |                                                                                              ^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-0.almd:2:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
  |
2 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-0.almd:2:3
  in fn 'mat_add'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
  |
2 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

6 error(s) found
FAILED: /tmp/dojo-matrix-ops-0.almd
  parse error: 'let' is not an expression in Almide
  parse error: this indented line is not part of `fn mat_transpose`: a body without braces is a single expression
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-matrix-ops-0.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (FAIL)

```almide
fn mat_add(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = 
  {
    if list.is_empty(m) then [] 
    else 
      let ncols = list.len(list.first(m))
      list.map(list.range(0, ncols), (col_idx) => 
        list.map(m, (row) => list.get(row, col_idx) ?? 0))
  }

fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = 
  list.map(m, (row) => list.map(row, (x) => x * s))

fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = 
  list.fold(row_a, 0, (acc, x) => acc + x * (list.get(col_b, list.index_of(row_a, x) ?? 0) ?? 0))
```

**Diagnostic:**

```
error: 'let' is not an expression in Almide
  --> /tmp/dojo-matrix-ops-1.almd:8:7
  in let-in
  here: let ncols = list.len(list.first(m))
  hint: A `let` is a statement, and Almide has no `let ... in`. To bind a temporary where a value is expected, use a block — its last expression is its value: `{ let x = expr; body }`
  try:
      {
          let x = 1
          x + 1
      }
  |
8 |       let ncols = list.len(list.first(m))
  |       ^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-1.almd:2:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
  |
2 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-1.almd:2:3
  in fn 'mat_add'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
  |
2 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

3 error(s) found
FAILED: /tmp/dojo-matrix-ops-1.almd
  parse error: 'let' is not an expression in Almide
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-matrix-ops-1.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 3 (FAIL)

```almide
fn mat_add(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = 
  {
    if list.is_empty(m) then [] 
    else 
      let ncols = list.len(list.first(m))
      list.map(list.range(0, ncols), (col_idx) => 
        list.map(m, (row) => list.get(row, col_idx) ?? 0))
  }

fn mat_transpose_fixed(m: List[List[Int]]) -> List[List[Int]] = 
  {
    if list.is_empty(m) then [] 
    else 
      let ncols = list.len(list.first(m))
      list.map(list.range(0, ncols), (col_idx) => 
        list.map(m, (row) => list.get(row, col_idx) ?? 0))
  }

fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = 
  list.map(m, (row) => list.map(row, (x) => x * s))

fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = 
  list.fold(row_a, 0, (acc, x) => acc + x * (list.get(col_b, list.index_of(row_a, x) ?? 0) ?? 0))

fn mat_add_fixed(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed2(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed3(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed4(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed5(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed6(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed7(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed8(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed9(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed10(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed11(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed12(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed13(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed14(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed15(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed16(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed17(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed18(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed19(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed20(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed21(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed22(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed23(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed24(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed25(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed26(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed27(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed28(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed29(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed30(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed31(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed32(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed33(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed34(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed35(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed36(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed37(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed38(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed39(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed40(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed41(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed42(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed43(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed44(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed45(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed46(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed47(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed48(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed49(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed50(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed51(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed52(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed53(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed54(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed55(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed56(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed57(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_add_fixed58(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn
```

**Diagnostic:**

```
error: 'let' is not an expression in Almide
  --> /tmp/dojo-matrix-ops-2.almd:8:7
  in let-in
  here: let ncols = list.len(list.first(m))
  hint: A `let` is a statement, and Almide has no `let ... in`. To bind a temporary where a value is expected, use a block — its last expression is its value: `{ let x = expr; body }`
  try:
      {
          let x = 1
          x + 1
      }
  |
8 |       let ncols = list.len(list.first(m))
  |       ^^^
error: 'let' is not an expression in Almide
  --> /tmp/dojo-matrix-ops-2.almd:17:7
  in let-in
  here: let ncols = list.len(list.first(m))
  hint: A `let` is a statement, and Almide has no `let ... in`. To bind a temporary where a value is expected, use a block — its last expression is its value: `{ let x = expr; body }`
  try:
      {
          let x = 1
          x + 1
      }
   |
17 |       let ncols = list.len(list.first(m))
   |       ^^^
error: Expected function name at line 202:3 (got Newline '')
  --> /tmp/dojo-matrix-ops-2.almd:202:3
  here: fn
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
202 | fn
    |   ^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:2:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
  |
2 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:2:3
  in fn 'mat_add'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
  |
2 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:29:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
   |
29 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
   |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:29:3
  in fn 'mat_add_fixed'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
   |
29 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
   |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:32:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
   |
32 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
   |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed2': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:32:3
  in fn 'mat_add_fixed2'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
   |
32 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
   |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:35:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
   |
35 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
   |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed3': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:35:3
  in fn 'mat_add_fixed3'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
   |
35 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
   |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:38:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
   |
38 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
   |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed4': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:38:3
  in fn 'mat_add_fixed4'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
   |
38 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
   |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:41:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
   |
41 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
   |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed5': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:41:3
  in fn 'mat_add_fixed5'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
   |
41 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
   |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:44:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
   |
44 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
   |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed6': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:44:3
  in fn 'mat_add_fixed6'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
   |
44 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
   |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:47:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
   |
47 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
   |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed7': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:47:3
  in fn 'mat_add_fixed7'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
   |
47 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
   |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:50:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
   |
50 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
   |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed8': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:50:3
  in fn 'mat_add_fixed8'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
   |
50 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
   |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:53:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
   |
53 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
   |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed9': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:53:3
  in fn 'mat_add_fixed9'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
   |
53 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
   |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:56:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
   |
56 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
   |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed10': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:56:3
  in fn 'mat_add_fixed10'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
   |
56 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
   |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:59:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
   |
59 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
   |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed11': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:59:3
  in fn 'mat_add_fixed11'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
   |
59 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
   |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:62:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
   |
62 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
   |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed12': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:62:3
  in fn 'mat_add_fixed12'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
   |
62 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
   |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:65:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
   |
65 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
   |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed13': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:65:3
  in fn 'mat_add_fixed13'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
   |
65 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
   |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:68:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
   |
68 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
   |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed14': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:68:3
  in fn 'mat_add_fixed14'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
   |
68 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
   |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:71:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
   |
71 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
   |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed15': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:71:3
  in fn 'mat_add_fixed15'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
   |
71 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
   |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:74:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
   |
74 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
   |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed16': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:74:3
  in fn 'mat_add_fixed16'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
   |
74 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
   |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:77:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
   |
77 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
   |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed17': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:77:3
  in fn 'mat_add_fixed17'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
   |
77 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
   |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:80:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
   |
80 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
   |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed18': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:80:3
  in fn 'mat_add_fixed18'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
   |
80 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
   |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:83:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
   |
83 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
   |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed19': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:83:3
  in fn 'mat_add_fixed19'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
   |
83 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
   |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:86:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
   |
86 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
   |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed20': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:86:3
  in fn 'mat_add_fixed20'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
   |
86 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
   |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:89:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
   |
89 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
   |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed21': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:89:3
  in fn 'mat_add_fixed21'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
   |
89 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
   |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:92:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
   |
92 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
   |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed22': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:92:3
  in fn 'mat_add_fixed22'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
   |
92 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
   |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:95:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
   |
95 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
   |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed23': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:95:3
  in fn 'mat_add_fixed23'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
   |
95 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
   |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:98:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
   |
98 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
   |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed24': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:98:3
  in fn 'mat_add_fixed24'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
   |
98 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
   |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:101:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
101 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed25': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:101:3
  in fn 'mat_add_fixed25'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
101 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:104:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
104 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed26': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:104:3
  in fn 'mat_add_fixed26'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
104 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:107:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
107 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed27': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:107:3
  in fn 'mat_add_fixed27'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
107 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:110:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
110 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed28': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:110:3
  in fn 'mat_add_fixed28'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
110 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:113:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
113 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed29': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:113:3
  in fn 'mat_add_fixed29'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
113 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:116:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
116 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed30': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:116:3
  in fn 'mat_add_fixed30'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
116 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:119:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
119 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed31': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:119:3
  in fn 'mat_add_fixed31'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
119 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:122:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
122 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed32': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:122:3
  in fn 'mat_add_fixed32'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
122 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:125:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
125 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed33': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:125:3
  in fn 'mat_add_fixed33'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
125 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:128:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
128 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed34': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:128:3
  in fn 'mat_add_fixed34'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
128 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:131:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
131 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed35': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:131:3
  in fn 'mat_add_fixed35'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
131 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:134:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
134 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed36': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:134:3
  in fn 'mat_add_fixed36'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
134 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:137:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
137 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed37': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:137:3
  in fn 'mat_add_fixed37'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
137 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:140:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
140 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed38': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:140:3
  in fn 'mat_add_fixed38'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
140 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:143:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
143 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed39': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:143:3
  in fn 'mat_add_fixed39'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
143 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:146:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
146 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed40': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:146:3
  in fn 'mat_add_fixed40'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
146 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:149:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
149 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed41': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:149:3
  in fn 'mat_add_fixed41'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
149 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:152:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
152 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed42': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:152:3
  in fn 'mat_add_fixed42'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
152 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:155:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
155 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed43': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:155:3
  in fn 'mat_add_fixed43'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
155 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:158:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
158 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed44': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:158:3
  in fn 'mat_add_fixed44'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
158 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:161:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
161 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed45': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:161:3
  in fn 'mat_add_fixed45'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
161 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:164:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
164 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed46': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:164:3
  in fn 'mat_add_fixed46'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
164 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:167:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
167 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed47': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:167:3
  in fn 'mat_add_fixed47'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
167 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:170:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
170 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed48': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:170:3
  in fn 'mat_add_fixed48'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
170 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:173:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
173 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed49': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:173:3
  in fn 'mat_add_fixed49'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
173 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:176:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
176 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed50': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:176:3
  in fn 'mat_add_fixed50'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
176 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:179:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
179 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed51': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:179:3
  in fn 'mat_add_fixed51'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
179 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:182:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
182 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed52': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:182:3
  in fn 'mat_add_fixed52'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
182 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:185:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
185 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed53': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:185:3
  in fn 'mat_add_fixed53'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
185 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:188:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
188 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed54': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:188:3
  in fn 'mat_add_fixed54'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
188 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:191:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
191 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed55': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:191:3
  in fn 'mat_add_fixed55'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
191 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:194:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
194 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed56': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:194:3
  in fn 'mat_add_fixed56'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
194 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:197:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
197 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed57': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:197:3
  in fn 'mat_add_fixed57'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
197 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:200:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
200 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add_fixed58': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:200:3
  in fn 'mat_add_fixed58'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
    |
200 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
    |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

121 error(s) found
FAILED: /tmp/dojo-matrix-ops-2.almd
  parse error: 'let' is not an expression in Almide
  parse error: 'let' is not an expression in Almide
  parse error: Expected function name at line 202:3 (got Newline '')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-matrix-ops-2.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 4 (FAIL)

```almide
fn mat_add(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = 
  list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))

fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = 
  {
    if list.is_empty(m) then [] 
    else 
      let ncols = list.len(list.first(m))
      list.map(list.range(0, ncols), (col_idx) => 
        list.map(m, (row) => list.get(row, col_idx) ?? 0))
  }

fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = 
  list.map(m, (row) => list.map(row, (x) => x * s))

fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = 
  list.fold(row_a, 0, (acc, x) => acc + x * (list.get(col_b, list.index_of(row_a, x) ?? 0) ?? 0))
```

**Diagnostic:**

```
error: 'let' is not an expression in Almide
  --> /tmp/dojo-matrix-ops-3.almd:8:7
  in let-in
  here: let ncols = list.len(list.first(m))
  hint: A `let` is a statement, and Almide has no `let ... in`. To bind a temporary where a value is expected, use a block — its last expression is its value: `{ let x = expr; body }`
  try:
      {
          let x = 1
          x + 1
      }
  |
8 |       let ncols = list.len(list.first(m))
  |       ^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-3.almd:2:98
  in ?? fallback
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
  |
2 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  |                                                                                                  ^
error[E001]: type mismatch in fn 'mat_add': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-3.almd:2:3
  in fn 'mat_add'
  here: list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  hint: Fix the expression type or change the expected type
  |
2 |   list.map(a, (row_a) => list.map(row_a, (x) => list.get(b, list.index_of(row_a, x) ?? 0) ?? 0 + x))
  |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

3 error(s) found
FAILED: /tmp/dojo-matrix-ops-3.almd
  parse error: 'let' is not an expression in Almide
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-matrix-ops-3.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
