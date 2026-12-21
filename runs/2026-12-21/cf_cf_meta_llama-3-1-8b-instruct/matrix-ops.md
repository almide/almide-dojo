# matrix-ops

- **model**: `cf:@cf/meta/llama-3.1-8b-instruct`
- **state**: `measured`
- **success**: no
- **retries**: 3
- **category**: parse-error

## Attempts

### Attempt 1 (FAIL)

```almide
fn mat_add(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = {
  list.map(a, (row_a) => {
    list.map(row_a, (x) => {
      list.get(b, list.index_of(a, row_a)) ?? [0] -> [x]
    })
  })
}

fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
  if list.is_empty(m) then [] else {
    let ncols = list.len(list.first(m)) -> int
    list.map(list.range(0, ncols), (i) => {
      list.map(m, (row) => {
        list.get(row, i) ?? 0
      })
    })
  }
}

fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
  list.map(m, (row) => {
    list.map(row, (x) => x * s)
  })
}

fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
  list.fold(row_a, 0, (acc, x) => acc + x * list.get(col_b, list.index_of(row_a, x)) ?? 0)
}
```

**Diagnostic:**

```
error: Expected expression at line 4:51 (got Arrow '->')
  --> /tmp/dojo-matrix-ops-0.almd:4:51
  here: list.get(b, list.index_of(a, row_a)) ?? [0] -> [x]
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
  |
4 |       list.get(b, list.index_of(a, row_a)) ?? [0] -> [x]
  |                                                   ^
error: a lambda does not write its return type at line 11:41
  --> /tmp/dojo-matrix-ops-0.almd:11:41
  here: let ncols = list.len(list.first(m)) -> int
  hint: It is inferred: `(x: Int) => x * 2`. To state it, give the name a type: `let f: (Int) -> Int = (x) => ...`.
   |
11 |     let ncols = list.len(list.first(m)) -> int
   |                                         ^
error[E005]: argument 'i' expects Int but got Option[Int]
  --> /tmp/dojo-matrix-ops-0.almd:27:61
  in call to list.get()
  here: list.fold(row_a, 0, (acc, x) => acc + x * list.get(col_b, list.index_of(row_a, x)) ?? 0)
  hint: the argument is an Option[Int] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
   |
27 |   list.fold(row_a, 0, (acc, x) => acc + x * list.get(col_b, list.index_of(row_a, x)) ?? 0)
   |                                                             ^^^^^^^^^^^^^^^^^^^^^^^
error: operator '*' requires numeric types but got Int and Option[Int]
  --> /tmp/dojo-matrix-ops-0.almd:27:61
  in operator *
  here: list.fold(row_a, 0, (acc, x) => acc + x * list.get(col_b, list.index_of(row_a, x)) ?? 0)
  hint: Use numeric types (Int or Float)
   |
27 |   list.fold(row_a, 0, (acc, x) => acc + x * list.get(col_b, list.index_of(row_a, x)) ?? 0)
   |                                                             ^^^^^^^^^^^^^^^^^^^^^^^
error[E034]: operator '??' requires Option or Result type but got Int
  --> /tmp/dojo-matrix-ops-0.almd:27:89
  in operator ??
  here: list.fold(row_a, 0, (acc, x) => acc + x * list.get(col_b, list.index_of(row_a, x)) ?? 0)
  hint: Use '??' only on Option[T] or Result[T, E] values
   |
27 |   list.fold(row_a, 0, (acc, x) => acc + x * list.get(col_b, list.index_of(row_a, x)) ?? 0)
   |                                                                                         ^

5 error(s) found
FAILED: /tmp/dojo-matrix-ops-0.almd
  parse error: Expected expression at line 4:51 (got Arrow '->')
  parse error: a lambda does not write its return type at line 11:41
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-matrix-ops-0.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (FAIL)

```almide
fn mat_add(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = {
  list.map(a, (row_a) => {
    list.map(row_a, (x) => {
      list.get(b, list.index_of(a, row_a)) ?? [0] -> x
    })
  })
}

fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
  if list.is_empty(m) then [] else {
    let ncols = list.len(list.first(m))
    list.map(list.range(0, ncols), (i) => {
      list.map(m, (row) => {
        list.get(row, i) ?? 0
      })
    })
  }
}

fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
  list.map(m, (row) => {
    list.map(row, (x) => x * s)
  })
}

fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
  list.fold(row_a, 0, (acc, x) => {
    let idx = list.index_of(col_b, x)
    acc + x * (list.get(col_b, idx) ?? 0)
  })
}
```

**Diagnostic:**

```
error: Expected expression at line 4:51 (got Arrow '->')
  --> /tmp/dojo-matrix-ops-1.almd:4:51
  here: list.get(b, list.index_of(a, row_a)) ?? [0] -> x
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
  |
4 |       list.get(b, list.index_of(a, row_a)) ?? [0] -> x
  |                                                   ^
error[E005]: argument 'xs' expects List[A] but got Option[List[Int]]
  --> /tmp/dojo-matrix-ops-1.almd:11:26
  in call to list.len()
  here: let ncols = list.len(list.first(m))
  hint: the argument is an Option[List[Int]] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
   |
11 |     let ncols = list.len(list.first(m))
   |                          ^^^^^^^^^^^^^
error[E005]: argument 'i' expects Int but got Option[Int]
  --> /tmp/dojo-matrix-ops-1.almd:29:32
  in call to list.get()
  here: acc + x * (list.get(col_b, idx) ?? 0)
  hint: the argument is an Option[Int] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
   |
29 |     acc + x * (list.get(col_b, idx) ?? 0)
   |                                ^^^

3 error(s) found
FAILED: /tmp/dojo-matrix-ops-1.almd
  parse error: Expected expression at line 4:51 (got Arrow '->')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-matrix-ops-1.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 3 (FAIL)

```almide
fn mat_add(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = {
  list.map(a, (row_a) => {
    list.map(row_a, (x) => {
      list.get(b, list.index_of(a, row_a)) ?? [0] -> x
    })
  })
}

fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
  if list.is_empty(m) then [] else {
    let ncols = list.len(list.first(m)) ?? 0
    list.map(list.range(0, ncols), (i) => {
      list.map(m, (row) => {
        list.get(row, i) ?? 0
      })
    })
  }
}

fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
  list.map(m, (row) => {
    list.map(row, (x) => x * s)
  })
}

fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
  list.fold(row_a, 0, (acc, x) => {
    let idx = list.index_of(col_b, x)
    acc + x * (list.get(col_b, idx) ?? 0)
  })
}
```

**Diagnostic:**

```
error: Expected expression at line 4:51 (got Arrow '->')
  --> /tmp/dojo-matrix-ops-2.almd:4:51
  here: list.get(b, list.index_of(a, row_a)) ?? [0] -> x
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
  |
4 |       list.get(b, list.index_of(a, row_a)) ?? [0] -> x
  |                                                   ^
error[E005]: argument 'xs' expects List[A] but got Option[List[Int]]
  --> /tmp/dojo-matrix-ops-2.almd:11:26
  in call to list.len()
  here: let ncols = list.len(list.first(m)) ?? 0
  hint: the argument is an Option[List[Int]] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
   |
11 |     let ncols = list.len(list.first(m)) ?? 0
   |                          ^^^^^^^^^^^^^
error[E034]: operator '??' requires Option or Result type but got Int
  --> /tmp/dojo-matrix-ops-2.almd:11:44
  in operator ??
  here: let ncols = list.len(list.first(m)) ?? 0
  hint: Use '??' only on Option[T] or Result[T, E] values
   |
11 |     let ncols = list.len(list.first(m)) ?? 0
   |                                            ^
error[E005]: argument 'i' expects Int but got Option[Int]
  --> /tmp/dojo-matrix-ops-2.almd:29:32
  in call to list.get()
  here: acc + x * (list.get(col_b, idx) ?? 0)
  hint: the argument is an Option[Int] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
   |
29 |     acc + x * (list.get(col_b, idx) ?? 0)
   |                                ^^^

4 error(s) found
FAILED: /tmp/dojo-matrix-ops-2.almd
  parse error: Expected expression at line 4:51 (got Arrow '->')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-matrix-ops-2.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 4 (FAIL)

```almide
fn mat_add(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = {
  list.map(a, (row_a) => {
    list.map(row_a, (x) => {
      list.get(b, list.index_of(a, row_a)) ?? [0] -> x
    })
  })
}

fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
  if list.is_empty(m) then [] else {
    let ncols = list.len(list.first(m)) ?? 0
    list.map(list.range(0, ncols), (i) => {
      list.map(m, (row) => {
        list.get(row, i) ?? 0
      })
    })
  }
}

fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
  list.map(m, (row) => {
    list.map(row, (x) => x * s)
  })
}

fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
  list.fold(row_a, 0, (acc, x) => {
    let idx = list.index_of(col_b, x)
    acc + x * (list.get(col_b, idx) ?? 0)
  })
}

fn mat_add(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = {
  list.map(a, (row_a) => {
    list.map(row_a, (x) => {
      list.get(b, list.index_of(a, row_a)) ?? [0] -> x
    })
  })
}

fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
  if list.is_empty(m) then [] else {
    let ncols = list.len(list.first(m)) ?? 0
    list.map(list.range(0, ncols), (i) => {
      list.map(m, (row) => {
        list.get(row, i) ?? 0
      })
    })
  }
}

fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
  list.map(m, (row) => {
    list.map(row, (x) => x * s)
  })
}

fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
  list.fold(row_a, 0, (acc, x) => {
    let idx = list.index_of(col_b, x)
    acc + x * (list.get(col_b, idx) ?? 0)
  })
}

fn mat_add(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = {
  list.map(a, (row_a) => {
    list.map(row_a, (x) => {
      list.get(b, list.index_of(a, row_a)) ?? [0] -> x
    })
  })
}

fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
  if list.is_empty(m) then [] else {
    let ncols = list.len(list.first(m)) ?? 0
    list.map(list.range(0, ncols), (i) => {
      list.map(m, (row) => {
        list.get(row, i) ?? 0
      })
    })
  }
}

fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
  list.map(m, (row) => {
    list.map(row, (x) => x * s)
  })
}

fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
  list.fold(row_a, 0, (acc, x) => {
    let idx = list.index_of(col_b, x)
    acc + x * (list.get(col_b, idx) ?? 0)
  })
}

fn mat_add(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = {
  list.map(a, (row_a) => {
    list.map(row_a, (x) => {
      list.get(b, list.index_of(a, row_a)) ?? [0] -> x
    })
  })
}

fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
  if list.is_empty(m) then [] else {
    let ncols = list.len(list.first(m)) ?? 0
    list.map(list.range(0, ncols), (i) => {
      list.map(m, (row) => {
        list.get(row, i) ?? 0
      })
    })
  }
}

fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
  list.map(m, (row) => {
    list.map(row, (x) => x * s)
  })
}

fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
  list.fold(row_a, 0, (acc, x) => {
    let idx = list.index_of(col_b, x)
    acc + x * (list.get(col_b, idx) ?? 0)
  })
}

fn mat_add(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = {
  list.map(a, (row_a) => {
    list.map(row_a, (x) => {
      list.get(b, list.index_of(a, row_a)) ?? [0] -> x
    })
  })
}

fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
  if list.is_empty(m) then [] else {
    let ncols = list.len(list.first(m)) ?? 0
    list.map(list.range(0, ncols), (i) => {
      list.map(m, (row) => {
        list.get(row, i) ?? 0
      })
    })
  }
}

fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
  list.map(m, (row) => {
    list.map(row, (x) => x * s)
  })
}

fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
  list.fold(row_a, 0, (acc, x) => {
    let idx = list.index_of(col_b, x)
    acc + x * (list.get(col_b, idx) ?? 0)
  })
}

fn mat_add(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = {
  list.map(a, (row_a) => {
    list.map(row_a, (x) => {
      list.get(b, list.index_of(a, row_a)) ?? [0] -> x
    })
  })
}

fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
  if list.is_empty(m) then [] else {
    let ncols = list.len(list.first(m)) ?? 0
    list.map(list.range(0, ncols), (i) => {
      list.map(m, (row) => {
        list.get(row, i) ?? 0
      })
    })
  }
}

fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
  list.map(m, (row) => {
    list.map(row, (x) => x * s)
  })
}

fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
  list.fold(row_a, 0, (acc, x) => {
    let idx = list.index_of(col_b, x)
    acc + x * (list.get(col_b, idx) ?? 0)
  })
}

fn mat_add(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = {
  list.map(a, (row_a) => {
    list.map(row_a, (x) => {
      list.get(b, list.index_of(a, row_a)) ?? [0] -> x
    })
  })
}

fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
  if list.is_empty(m) then [] else {
    let ncols = list.len(list.first(m)) ?? 0
    list.map(list.range(0, ncols), (i) => {
      list.map(m, (row) => {
        list.get(row, i) ?? 0
      })
    })
  }
}

fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
  list.map(m, (row) => {
    list.map(row, (x) => x * s)
  })
}

fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
  list.fold(row_a, 0, (acc, x) => {
    let idx = list.index_of(col_b, x)
    acc + x * (list.get(col_b, idx) ?? 0)
  })
}

fn mat_add(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = {
  list.map(a, (row_a) => {
    list.map(row_a, (x) => {
      list.get(b, list.index_of(a, row_a)) ?? [0] -> x
    })
  })
}

fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
  if list.is_empty(m) then [] else {
    let ncols = list.len(list.first(m)) ?? 0
    list.map(list.range(0, ncols), (i) => {
      list.map(m, (row) => {
        list.get(row, i) ?? 0
      })
    })
  }
}

fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
  list.map(m, (row) => {
    list.map(row, (x) => x * s)
  })
}

fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
  list.fold(row_a, 0, (acc, x) => {
    let idx = list.index_of(col_b, x)
    acc + x * (list.get(col_b, idx) ?? 0)
  })
}

fn mat_add(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = {
  list.map(a, (row_a) => {
    list.map(row_a, (x) => {
      list.get(b, list.index_of(a, row_a)) ?? [0] -> x
    })
  })
}

fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
  if list.is_empty(m) then [] else {
    let ncols = list.len(list.first(m)) ?? 0
    list.map(list.range(0, ncols), (i) => {
      list.map(m, (row) => {
        list.get(row, i) ?? 0
      })
    })
  }
}

fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
  list.map(m, (row) => {
    list.map(row, (x) => x * s)
  })
}

fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
  list.fold(row_a, 0, (acc, x) => {
    let idx = list.index_of(col_b, x)
    acc + x * (list.get(col_b, idx) ?? 0)
  })
}

fn mat_add(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = {
  list.map(a, (row_a) => {
    list.map(row_a, (x) => {
      list.get(b, list.index_of(a, row_a)) ?? [0] -> x
    })
  })
}

fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
  if list.is_empty(m) then [] else {
    let ncols = list.len(list.first(m)) ?? 0
    list.map(list.range(0, ncols), (i) => {
      list.map(m, (row) => {
        list.get(row, i) ?? 0
      })
    })
  }
}

fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
  list.map(m, (row) => {
    list.map(row, (x) => x * s)
  })
}

fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
  list.fold(row_a, 0, (acc, x) => {
    let idx = list.index_of(col_b, x)
    acc + x * (list.get(col_b, idx) ?? 0)
  })
}

fn mat_add(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = {
  list.map(a, (row_a) => {
    list.map(row_a, (x) => {
      list.get(b, list.index_of(a, row_a)) ?? [0] -> x
    })
  })
}

fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
  if list.is_empty(m) then [] else {
    let ncols = list.len(list.first(m)) ?? 0
    list.map(list.range(0, ncols), (i) => {
      list.map(m, (row) => {
        list.get(row, i) ?? 0
      })
    })
  }
}

fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
  list.map(m, (row) => {
    list.map(row, (x) => x * s)
  })
}

fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
  list.fold(row_a, 0, (acc, x) => {
    let idx = list.index_of(col_b, x)
    acc + x * (list.get(col_b, idx) ?? 0)
  })
}

fn mat_add(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = {
  list.map(a, (row_a) => {
    list.map(row_a, (x) => {
      list.get(b, list.index_of(a, row_a)) ?? [0] -> x
    })
  })
}

fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
  if list.is_empty(m) then [] else {
    let ncols = list.len(list.first(m)) ?? 0
    list.map(list.range(0, ncols), (i) => {
      list.map(m, (row) => {
        list.get(row, i) ?? 0
      })
    })
  }
}

fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
  list.map(m, (row) => {
    list.map(row, (x) => x * s)
  })
}

fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
  list.fold(row_a, 0, (acc, x) => {
    let idx = list.index_of(col_b, x)
    acc + x * (list.get(col_b, idx) ?? 0)
  })
}

fn mat_add(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = {
  list.map(a, (row_a) => {
    list.map(row_a, (x) => {
      list.get(b, list.index_of(a, row_a)) ?? [0] -> x
    })
  })
}

fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
  if list.is_empty(m) then [] else {
    let ncols = list.len(list.first(m)) ?? 0
    list.map(list.range(0, ncols), (i) => {
      list.map(m, (row) => {
        list.get(row, i) ?? 0
      })
    })
  }
}

fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
  list.map(m, (row) => {
    list.map(row, (x) => x * s)
  })
}

fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
  list.fold(row_a, 0, (acc, x) => {
    let idx = list.index_of(col_b, x)
    acc + x * (list.get(col_b, idx) ?? 0)
  })
}

fn mat_add(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = {
  list.map(a, (row_a) => {
    list.map(row_a, (x) => {
      list.get(b, list.index_of(a, row_a)) ?? [0] -> x
    })
  })
}

fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
  if list.is_empty(m) then [] else {
    let ncols = list.len(list.first(m)) ?? 0
    list.map(list.range(0, ncols), (i) => {
      list.map(m, (row) => {
        list.get(row, i) ?? 0
      })
    })
  }
}

fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
  list.map(m, (row) => {
    list.map(row, (x) => x * s)
  })
}

fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
  list.fold(row_a, 0, (acc, x) => {
    let idx = list.index_of(col_b, x)
    acc + x * (list.get(col_b, idx) ?? 0)
  })
}

fn mat_add(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = {
  list.map(a, (row_a) => {
    list.map(row_a, (x) => {
      list.get(b, list.index_of(a, row_a)) ?? [0] -> x
    })
  })
}

fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
  if list.is_empty(m) then [] else {
    let ncols = list.len(list.first(m)) ?? 0
    list.map(list.range(0, ncols), (i) => {
      list.map(m, (row) => {
        list.get(row, i) ?? 0
      })
    })
  }
}

fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
  list.map(m, (row) => {
    list.map(row, (x) => x * s)
  })
}

fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
  list.fold(row_a, 0, (acc, x) => {
    let idx = list.index_of(col_b, x)
    acc + x * (list.get(col_b, idx) ?? 0)
  })
}

fn mat_add(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = {
  list.map(a, (row_a) => {
    list.map(row_a, (x) => {
      list.get(b, list.index_of(a, row_a)) ?? [0] -> x
    })
  })
}

fn mat_transpose(m: List
```

**Diagnostic:**

```
error: Expected expression at line 4:51 (got Arrow '->')
  --> /tmp/dojo-matrix-ops-3.almd:4:51
  here: list.get(b, list.index_of(a, row_a)) ?? [0] -> x
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
  |
4 |       list.get(b, list.index_of(a, row_a)) ?? [0] -> x
  |                                                   ^
error: Expected expression at line 36:51 (got Arrow '->')
  --> /tmp/dojo-matrix-ops-3.almd:36:51
  here: list.get(b, list.index_of(a, row_a)) ?? [0] -> x
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
36 |       list.get(b, list.index_of(a, row_a)) ?? [0] -> x
   |                                                   ^
error: Expected expression at line 68:51 (got Arrow '->')
  --> /tmp/dojo-matrix-ops-3.almd:68:51
  here: list.get(b, list.index_of(a, row_a)) ?? [0] -> x
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
68 |       list.get(b, list.index_of(a, row_a)) ?? [0] -> x
   |                                                   ^
error: Expected expression at line 100:51 (got Arrow '->')
  --> /tmp/dojo-matrix-ops-3.almd:100:51
  here: list.get(b, list.index_of(a, row_a)) ?? [0] -> x
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
100 |       list.get(b, list.index_of(a, row_a)) ?? [0] -> x
    |                                                   ^
error: Expected expression at line 132:51 (got Arrow '->')
  --> /tmp/dojo-matrix-ops-3.almd:132:51
  here: list.get(b, list.index_of(a, row_a)) ?? [0] -> x
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
132 |       list.get(b, list.index_of(a, row_a)) ?? [0] -> x
    |                                                   ^
error: Expected expression at line 164:51 (got Arrow '->')
  --> /tmp/dojo-matrix-ops-3.almd:164:51
  here: list.get(b, list.index_of(a, row_a)) ?? [0] -> x
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
164 |       list.get(b, list.index_of(a, row_a)) ?? [0] -> x
    |                                                   ^
error: Expected expression at line 196:51 (got Arrow '->')
  --> /tmp/dojo-matrix-ops-3.almd:196:51
  here: list.get(b, list.index_of(a, row_a)) ?? [0] -> x
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
196 |       list.get(b, list.index_of(a, row_a)) ?? [0] -> x
    |                                                   ^
error: Expected expression at line 228:51 (got Arrow '->')
  --> /tmp/dojo-matrix-ops-3.almd:228:51
  here: list.get(b, list.index_of(a, row_a)) ?? [0] -> x
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
228 |       list.get(b, list.index_of(a, row_a)) ?? [0] -> x
    |                                                   ^
error: Expected expression at line 260:51 (got Arrow '->')
  --> /tmp/dojo-matrix-ops-3.almd:260:51
  here: list.get(b, list.index_of(a, row_a)) ?? [0] -> x
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
260 |       list.get(b, list.index_of(a, row_a)) ?? [0] -> x
    |                                                   ^
error: Expected expression at line 292:51 (got Arrow '->')
  --> /tmp/dojo-matrix-ops-3.almd:292:51
  here: list.get(b, list.index_of(a, row_a)) ?? [0] -> x
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
292 |       list.get(b, list.index_of(a, row_a)) ?? [0] -> x
    |                                                   ^
error: Expected expression at line 324:51 (got Arrow '->')
  --> /tmp/dojo-matrix-ops-3.almd:324:51
  here: list.get(b, list.index_of(a, row_a)) ?? [0] -> x
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
324 |       list.get(b, list.index_of(a, row_a)) ?? [0] -> x
    |                                                   ^
error: Expected expression at line 356:51 (got Arrow '->')
  --> /tmp/dojo-matrix-ops-3.almd:356:51
  here: list.get(b, list.index_of(a, row_a)) ?? [0] -> x
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
356 |       list.get(b, list.index_of(a, row_a)) ?? [0] -> x
    |                                                   ^
error: Expected expression at line 388:51 (got Arrow '->')
  --> /tmp/dojo-matrix-ops-3.almd:388:51
  here: list.get(b, list.index_of(a, row_a)) ?? [0] -> x
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
388 |       list.get(b, list.index_of(a, row_a)) ?? [0] -> x
    |                                                   ^
error: Expected expression at line 420:51 (got Arrow '->')
  --> /tmp/dojo-matrix-ops-3.almd:420:51
  here: list.get(b, list.index_of(a, row_a)) ?? [0] -> x
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
420 |       list.get(b, list.index_of(a, row_a)) ?? [0] -> x
    |                                                   ^
error: Expected expression at line 452:51 (got Arrow '->')
  --> /tmp/dojo-matrix-ops-3.almd:452:51
  here: list.get(b, list.index_of(a, row_a)) ?? [0] -> x
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
452 |       list.get(b, list.index_of(a, row_a)) ?? [0] -> x
    |                                                   ^
error: Expected expression at line 484:51 (got Arrow '->')
  --> /tmp/dojo-matrix-ops-3.almd:484:51
  here: list.get(b, list.index_of(a, row_a)) ?? [0] -> x
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
484 |       list.get(b, list.index_of(a, row_a)) ?? [0] -> x
    |                                                   ^
error: Expected ')' to close function parameters opened at line 489:17
  --> /tmp/dojo-matrix-ops-3.almd:491:1
  here: test "mat_add 2x2" { assert_eq(mat_add([[1, 2], [3, 4]], [[5, 6], [7, 8]]), [[6, 8], [10, 12]]) }
  hint: Add ')' or check for a missing delimiter inside the function parameters
    |
489 | fn mat_transpose(m: List
    |                 --------------- '(' opened here
 ...
491 | test "mat_add 2x2" { assert_eq(mat_add([[1, 2], [3, 4]], [[5, 6], [7, 8]]), [[6, 8], [10, 12]]) }
    | ^^^^
error[E012]: duplicate function 'mat_transpose'
  at line 41
  in fn mat_transpose
  here: fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
   |
 9 | fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
   | ---------------------------------------- first definition of 'mat_transpose' here
...
41 | fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
   | ^
error[E012]: duplicate function 'mat_scale'
  at line 52
  in fn mat_scale
  here: fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
   |
20 | fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
   | ------------------------------------ first definition of 'mat_scale' here
...
52 | fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
   | ^
error[E012]: duplicate function 'mat_dot_row'
  at line 58
  in fn mat_dot_row
  here: fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
   |
26 | fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
   | -------------------------------------- first definition of 'mat_dot_row' here
...
58 | fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
   | ^
error[E012]: duplicate function 'mat_transpose'
  at line 73
  in fn mat_transpose
  here: fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
   |
 9 | fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
   | ---------------------------------------- first definition of 'mat_transpose' here
...
73 | fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
   | ^
error[E012]: duplicate function 'mat_scale'
  at line 84
  in fn mat_scale
  here: fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
   |
20 | fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
   | ------------------------------------ first definition of 'mat_scale' here
...
84 | fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
   | ^
error[E012]: duplicate function 'mat_dot_row'
  at line 90
  in fn mat_dot_row
  here: fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
   |
26 | fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
   | -------------------------------------- first definition of 'mat_dot_row' here
...
90 | fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
   | ^
error[E012]: duplicate function 'mat_transpose'
  at line 105
  in fn mat_transpose
  here: fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  9 | fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
    | ---------------------------------------- first definition of 'mat_transpose' here
 ...
105 | fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
    | ^
error[E012]: duplicate function 'mat_scale'
  at line 116
  in fn mat_scale
  here: fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
 20 | fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
    | ------------------------------------ first definition of 'mat_scale' here
 ...
116 | fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
    | ^
error[E012]: duplicate function 'mat_dot_row'
  at line 122
  in fn mat_dot_row
  here: fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
 26 | fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
    | -------------------------------------- first definition of 'mat_dot_row' here
 ...
122 | fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
    | ^
error[E012]: duplicate function 'mat_transpose'
  at line 137
  in fn mat_transpose
  here: fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  9 | fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
    | ---------------------------------------- first definition of 'mat_transpose' here
 ...
137 | fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
    | ^
error[E012]: duplicate function 'mat_scale'
  at line 148
  in fn mat_scale
  here: fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
 20 | fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
    | ------------------------------------ first definition of 'mat_scale' here
 ...
148 | fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
    | ^
error[E012]: duplicate function 'mat_dot_row'
  at line 154
  in fn mat_dot_row
  here: fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
 26 | fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
    | -------------------------------------- first definition of 'mat_dot_row' here
 ...
154 | fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
    | ^
error[E012]: duplicate function 'mat_transpose'
  at line 169
  in fn mat_transpose
  here: fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  9 | fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
    | ---------------------------------------- first definition of 'mat_transpose' here
 ...
169 | fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
    | ^
error[E012]: duplicate function 'mat_scale'
  at line 180
  in fn mat_scale
  here: fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
 20 | fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
    | ------------------------------------ first definition of 'mat_scale' here
 ...
180 | fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
    | ^
error[E012]: duplicate function 'mat_dot_row'
  at line 186
  in fn mat_dot_row
  here: fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
 26 | fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
    | -------------------------------------- first definition of 'mat_dot_row' here
 ...
186 | fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
    | ^
error[E012]: duplicate function 'mat_transpose'
  at line 201
  in fn mat_transpose
  here: fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  9 | fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
    | ---------------------------------------- first definition of 'mat_transpose' here
 ...
201 | fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
    | ^
error[E012]: duplicate function 'mat_scale'
  at line 212
  in fn mat_scale
  here: fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
 20 | fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
    | ------------------------------------ first definition of 'mat_scale' here
 ...
212 | fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
    | ^
error[E012]: duplicate function 'mat_dot_row'
  at line 218
  in fn mat_dot_row
  here: fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
 26 | fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
    | -------------------------------------- first definition of 'mat_dot_row' here
 ...
218 | fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
    | ^
error[E012]: duplicate function 'mat_transpose'
  at line 233
  in fn mat_transpose
  here: fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  9 | fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
    | ---------------------------------------- first definition of 'mat_transpose' here
 ...
233 | fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
    | ^
error[E012]: duplicate function 'mat_scale'
  at line 244
  in fn mat_scale
  here: fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
 20 | fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
    | ------------------------------------ first definition of 'mat_scale' here
 ...
244 | fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
    | ^
error[E012]: duplicate function 'mat_dot_row'
  at line 250
  in fn mat_dot_row
  here: fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
 26 | fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
    | -------------------------------------- first definition of 'mat_dot_row' here
 ...
250 | fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
    | ^
error[E012]: duplicate function 'mat_transpose'
  at line 265
  in fn mat_transpose
  here: fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  9 | fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
    | ---------------------------------------- first definition of 'mat_transpose' here
 ...
265 | fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
    | ^
error[E012]: duplicate function 'mat_scale'
  at line 276
  in fn mat_scale
  here: fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
 20 | fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
    | ------------------------------------ first definition of 'mat_scale' here
 ...
276 | fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
    | ^
error[E012]: duplicate function 'mat_dot_row'
  at line 282
  in fn mat_dot_row
  here: fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
 26 | fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
    | -------------------------------------- first definition of 'mat_dot_row' here
 ...
282 | fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
    | ^
error[E012]: duplicate function 'mat_transpose'
  at line 297
  in fn mat_transpose
  here: fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  9 | fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
    | ---------------------------------------- first definition of 'mat_transpose' here
 ...
297 | fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
    | ^
error[E012]: duplicate function 'mat_scale'
  at line 308
  in fn mat_scale
  here: fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
 20 | fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
    | ------------------------------------ first definition of 'mat_scale' here
 ...
308 | fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
    | ^
error[E012]: duplicate function 'mat_dot_row'
  at line 314
  in fn mat_dot_row
  here: fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
 26 | fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
    | -------------------------------------- first definition of 'mat_dot_row' here
 ...
314 | fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
    | ^
error[E012]: duplicate function 'mat_transpose'
  at line 329
  in fn mat_transpose
  here: fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  9 | fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
    | ---------------------------------------- first definition of 'mat_transpose' here
 ...
329 | fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
    | ^
error[E012]: duplicate function 'mat_scale'
  at line 340
  in fn mat_scale
  here: fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
 20 | fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
    | ------------------------------------ first definition of 'mat_scale' here
 ...
340 | fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
    | ^
error[E012]: duplicate function 'mat_dot_row'
  at line 346
  in fn mat_dot_row
  here: fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
 26 | fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
    | -------------------------------------- first definition of 'mat_dot_row' here
 ...
346 | fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
    | ^
error[E012]: duplicate function 'mat_transpose'
  at line 361
  in fn mat_transpose
  here: fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  9 | fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
    | ---------------------------------------- first definition of 'mat_transpose' here
 ...
361 | fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
    | ^
error[E012]: duplicate function 'mat_scale'
  at line 372
  in fn mat_scale
  here: fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
 20 | fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
    | ------------------------------------ first definition of 'mat_scale' here
 ...
372 | fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
    | ^
error[E012]: duplicate function 'mat_dot_row'
  at line 378
  in fn mat_dot_row
  here: fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
 26 | fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
    | -------------------------------------- first definition of 'mat_dot_row' here
 ...
378 | fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
    | ^
error[E012]: duplicate function 'mat_transpose'
  at line 393
  in fn mat_transpose
  here: fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  9 | fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
    | ---------------------------------------- first definition of 'mat_transpose' here
 ...
393 | fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
    | ^
error[E012]: duplicate function 'mat_scale'
  at line 404
  in fn mat_scale
  here: fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
 20 | fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
    | ------------------------------------ first definition of 'mat_scale' here
 ...
404 | fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
    | ^
error[E012]: duplicate function 'mat_dot_row'
  at line 410
  in fn mat_dot_row
  here: fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
 26 | fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
    | -------------------------------------- first definition of 'mat_dot_row' here
 ...
410 | fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
    | ^
error[E012]: duplicate function 'mat_transpose'
  at line 425
  in fn mat_transpose
  here: fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  9 | fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
    | ---------------------------------------- first definition of 'mat_transpose' here
 ...
425 | fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
    | ^
error[E012]: duplicate function 'mat_scale'
  at line 436
  in fn mat_scale
  here: fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
 20 | fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
    | ------------------------------------ first definition of 'mat_scale' here
 ...
436 | fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
    | ^
error[E012]: duplicate function 'mat_dot_row'
  at line 442
  in fn mat_dot_row
  here: fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
 26 | fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
    | -------------------------------------- first definition of 'mat_dot_row' here
 ...
442 | fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
    | ^
error[E012]: duplicate function 'mat_transpose'
  at line 457
  in fn mat_transpose
  here: fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  9 | fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
    | ---------------------------------------- first definition of 'mat_transpose' here
 ...
457 | fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
    | ^
error[E012]: duplicate function 'mat_scale'
  at line 468
  in fn mat_scale
  here: fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
 20 | fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
    | ------------------------------------ first definition of 'mat_scale' here
 ...
468 | fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
    | ^
error[E012]: duplicate function 'mat_dot_row'
  at line 474
  in fn mat_dot_row
  here: fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
 26 | fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
    | -------------------------------------- first definition of 'mat_dot_row' here
 ...
474 | fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
    | ^
error[E005]: argument 'xs' expects List[A] but got Option[List[Int]]
  --> /tmp/dojo-matrix-ops-3.almd:11:26
  in call to list.len()
  here: let ncols = list.len(list.first(m)) ?? 0
  hint: the argument is an Option[List[Int]] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
   |
11 |     let ncols = list.len(list.first(m)) ?? 0
   |                          ^^^^^^^^^^^^^
error[E034]: operator '??' requires Option or Result type but got Int
  --> /tmp/dojo-matrix-ops-3.almd:11:44
  in operator ??
  here: let ncols = list.len(list.first(m)) ?? 0
  hint: Use '??' only on Option[T] or Result[T, E] values
   |
11 |     let ncols = list.len(list.first(m)) ?? 0
   |                                            ^
error[E005]: argument 'i' expects Int but got Option[Int]
  --> /tmp/dojo-matrix-ops-3.almd:29:32
  in call to list.get()
  here: acc + x * (list.get(col_b, idx) ?? 0)
  hint: the argument is an Option[Int] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
   |
29 |     acc + x * (list.get(col_b, idx) ?? 0)
   |                                ^^^
error[E005]: argument 'xs' expects List[A] but got Option[List[Int]]
  --> /tmp/dojo-matrix-ops-3.almd:43:26
  in call to list.len()
  here: let ncols = list.len(list.first(m)) ?? 0
  hint: the argument is an Option[List[Int]] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
   |
43 |     let ncols = list.len(list.first(m)) ?? 0
   |                          ^^^^^^^^^^^^^
error[E034]: operator '??' requires Option or Result type but got Int
  --> /tmp/dojo-matrix-ops-3.almd:43:44
  in operator ??
  here: let ncols = list.len(list.first(m)) ?? 0
  hint: Use '??' only on Option[T] or Result[T, E] values
   |
43 |     let ncols = list.len(list.first(m)) ?? 0
   |                                            ^
error[E005]: argument 'i' expects Int but got Option[Int]
  --> /tmp/dojo-matrix-ops-3.almd:61:32
  in call to list.get()
  here: acc + x * (list.get(col_b, idx) ?? 0)
  hint: the argument is an Option[Int] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
   |
61 |     acc + x * (list.get(col_b, idx) ?? 0)
   |                                ^^^
error[E005]: argument 'xs' expects List[A] but got Option[List[Int]]
  --> /tmp/dojo-matrix-ops-3.almd:75:26
  in call to list.len()
  here: let ncols = list.len(list.first(m)) ?? 0
  hint: the argument is an Option[List[Int]] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
   |
75 |     let ncols = list.len(list.first(m)) ?? 0
   |                          ^^^^^^^^^^^^^
error[E034]: operator '??' requires Option or Result type but got Int
  --> /tmp/dojo-matrix-ops-3.almd:75:44
  in operator ??
  here: let ncols = list.len(list.first(m)) ?? 0
  hint: Use '??' only on Option[T] or Result[T, E] values
   |
75 |     let ncols = list.len(list.first(m)) ?? 0
   |                                            ^
error[E005]: argument 'i' expects Int but got Option[Int]
  --> /tmp/dojo-matrix-ops-3.almd:93:32
  in call to list.get()
  here: acc + x * (list.get(col_b, idx) ?? 0)
  hint: the argument is an Option[Int] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
   |
93 |     acc + x * (list.get(col_b, idx) ?? 0)
   |                                ^^^
error[E005]: argument 'xs' expects List[A] but got Option[List[Int]]
  --> /tmp/dojo-matrix-ops-3.almd:107:26
  in call to list.len()
  here: let ncols = list.len(list.first(m)) ?? 0
  hint: the argument is an Option[List[Int]] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
    |
107 |     let ncols = list.len(list.first(m)) ?? 0
    |                          ^^^^^^^^^^^^^
error[E034]: operator '??' requires Option or Result type but got Int
  --> /tmp/dojo-matrix-ops-3.almd:107:44
  in operator ??
  here: let ncols = list.len(list.first(m)) ?? 0
  hint: Use '??' only on Option[T] or Result[T, E] values
    |
107 |     let ncols = list.len(list.first(m)) ?? 0
    |                                            ^
error[E005]: argument 'i' expects Int but got Option[Int]
  --> /tmp/dojo-matrix-ops-3.almd:125:32
  in call to list.get()
  here: acc + x * (list.get(col_b, idx) ?? 0)
  hint: the argument is an Option[Int] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
    |
125 |     acc + x * (list.get(col_b, idx) ?? 0)
    |                                ^^^
error[E005]: argument 'xs' expects List[A] but got Option[List[Int]]
  --> /tmp/dojo-matrix-ops-3.almd:139:26
  in call to list.len()
  here: let ncols = list.len(list.first(m)) ?? 0
  hint: the argument is an Option[List[Int]] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
    |
139 |     let ncols = list.len(list.first(m)) ?? 0
    |                          ^^^^^^^^^^^^^
error[E034]: operator '??' requires Option or Result type but got Int
  --> /tmp/dojo-matrix-ops-3.almd:139:44
  in operator ??
  here: let ncols = list.len(list.first(m)) ?? 0
  hint: Use '??' only on Option[T] or Result[T, E] values
    |
139 |     let ncols = list.len(list.first(m)) ?? 0
    |                                            ^
error[E005]: argument 'i' expects Int but got Option[Int]
  --> /tmp/dojo-matrix-ops-3.almd:157:32
  in call to list.get()
  here: acc + x * (list.get(col_b, idx) ?? 0)
  hint: the argument is an Option[Int] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
    |
157 |     acc + x * (list.get(col_b, idx) ?? 0)
    |                                ^^^
error[E005]: argument 'xs' expects List[A] but got Option[List[Int]]
  --> /tmp/dojo-matrix-ops-3.almd:171:26
  in call to list.len()
  here: let ncols = list.len(list.first(m)) ?? 0
  hint: the argument is an Option[List[Int]] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
    |
171 |     let ncols = list.len(list.first(m)) ?? 0
    |                          ^^^^^^^^^^^^^
error[E034]: operator '??' requires Option or Result type but got Int
  --> /tmp/dojo-matrix-ops-3.almd:171:44
  in operator ??
  here: let ncols = list.len(list.first(m)) ?? 0
  hint: Use '??' only on Option[T] or Result[T, E] values
    |
171 |     let ncols = list.len(list.first(m)) ?? 0
    |                                            ^
error[E005]: argument 'i' expects Int but got Option[Int]
  --> /tmp/dojo-matrix-ops-3.almd:189:32
  in call to list.get()
  here: acc + x * (list.get(col_b, idx) ?? 0)
  hint: the argument is an Option[Int] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
    |
189 |     acc + x * (list.get(col_b, idx) ?? 0)
    |                                ^^^
error[E005]: argument 'xs' expects List[A] but got Option[List[Int]]
  --> /tmp/dojo-matrix-ops-3.almd:203:26
  in call to list.len()
  here: let ncols = list.len(list.first(m)) ?? 0
  hint: the argument is an Option[List[Int]] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
    |
203 |     let ncols = list.len(list.first(m)) ?? 0
    |                          ^^^^^^^^^^^^^
error[E034]: operator '??' requires Option or Result type but got Int
  --> /tmp/dojo-matrix-ops-3.almd:203:44
  in operator ??
  here: let ncols = list.len(list.first(m)) ?? 0
  hint: Use '??' only on Option[T] or Result[T, E] values
    |
203 |     let ncols = list.len(list.first(m)) ?? 0
    |                                            ^
error[E005]: argument 'i' expects Int but got Option[Int]
  --> /tmp/dojo-matrix-ops-3.almd:221:32
  in call to list.get()
  here: acc + x * (list.get(col_b, idx) ?? 0)
  hint: the argument is an Option[Int] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
    |
221 |     acc + x * (list.get(col_b, idx) ?? 0)
    |                                ^^^
error[E005]: argument 'xs' expects List[A] but got Option[List[Int]]
  --> /tmp/dojo-matrix-ops-3.almd:235:26
  in call to list.len()
  here: let ncols = list.len(list.first(m)) ?? 0
  hint: the argument is an Option[List[Int]] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
    |
235 |     let ncols = list.len(list.first(m)) ?? 0
    |                          ^^^^^^^^^^^^^
error[E034]: operator '??' requires Option or Result type but got Int
  --> /tmp/dojo-matrix-ops-3.almd:235:44
  in operator ??
  here: let ncols = list.len(list.first(m)) ?? 0
  hint: Use '??' only on Option[T] or Result[T, E] values
    |
235 |     let ncols = list.len(list.first(m)) ?? 0
    |                                            ^
error[E005]: argument 'i' expects Int but got Option[Int]
  --> /tmp/dojo-matrix-ops-3.almd:253:32
  in call to list.get()
  here: acc + x * (list.get(col_b, idx) ?? 0)
  hint: the argument is an Option[Int] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
    |
253 |     acc + x * (list.get(col_b, idx) ?? 0)
    |                                ^^^
error[E005]: argument 'xs' expects List[A] but got Option[List[Int]]
  --> /tmp/dojo-matrix-ops-3.almd:267:26
  in call to list.len()
  here: let ncols = list.len(list.first(m)) ?? 0
  hint: the argument is an Option[List[Int]] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
    |
267 |     let ncols = list.len(list.first(m)) ?? 0
    |                          ^^^^^^^^^^^^^
error[E034]: operator '??' requires Option or Result type but got Int
  --> /tmp/dojo-matrix-ops-3.almd:267:44
  in operator ??
  here: let ncols = list.len(list.first(m)) ?? 0
  hint: Use '??' only on Option[T] or Result[T, E] values
    |
267 |     let ncols = list.len(list.first(m)) ?? 0
    |                                            ^
error[E005]: argument 'i' expects Int but got Option[Int]
  --> /tmp/dojo-matrix-ops-3.almd:285:32
  in call to list.get()
  here: acc + x * (list.get(col_b, idx) ?? 0)
  hint: the argument is an Option[Int] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
    |
285 |     acc + x * (list.get(col_b, idx) ?? 0)
    |                                ^^^
error[E005]: argument 'xs' expects List[A] but got Option[List[Int]]
  --> /tmp/dojo-matrix-ops-3.almd:299:26
  in call to list.len()
  here: let ncols = list.len(list.first(m)) ?? 0
  hint: the argument is an Option[List[Int]] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
    |
299 |     let ncols = list.len(list.first(m)) ?? 0
    |                          ^^^^^^^^^^^^^
error[E034]: operator '??' requires Option or Result type but got Int
  --> /tmp/dojo-matrix-ops-3.almd:299:44
  in operator ??
  here: let ncols = list.len(list.first(m)) ?? 0
  hint: Use '??' only on Option[T] or Result[T, E] values
    |
299 |     let ncols = list.len(list.first(m)) ?? 0
    |                                            ^
error[E005]: argument 'i' expects Int but got Option[Int]
  --> /tmp/dojo-matrix-ops-3.almd:317:32
  in call to list.get()
  here: acc + x * (list.get(col_b, idx) ?? 0)
  hint: the argument is an Option[Int] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
    |
317 |     acc + x * (list.get(col_b, idx) ?? 0)
    |                                ^^^
error[E005]: argument 'xs' expects List[A] but got Option[List[Int]]
  --> /tmp/dojo-matrix-ops-3.almd:331:26
  in call to list.len()
  here: let ncols = list.len(list.first(m)) ?? 0
  hint: the argument is an Option[List[Int]] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
    |
331 |     let ncols = list.len(list.first(m)) ?? 0
    |                          ^^^^^^^^^^^^^
error[E034]: operator '??' requires Option or Result type but got Int
  --> /tmp/dojo-matrix-ops-3.almd:331:44
  in operator ??
  here: let ncols = list.len(list.first(m)) ?? 0
  hint: Use '??' only on Option[T] or Result[T, E] values
    |
331 |     let ncols = list.len(list.first(m)) ?? 0
    |                                            ^
error[E005]: argument 'i' expects Int but got Option[Int]
  --> /tmp/dojo-matrix-ops-3.almd:349:32
  in call to list.get()
  here: acc + x * (list.get(col_b, idx) ?? 0)
  hint: the argument is an Option[Int] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
    |
349 |     acc + x * (list.get(col_b, idx) ?? 0)
    |                                ^^^
error[E005]: argument 'xs' expects List[A] but got Option[List[Int]]
  --> /tmp/dojo-matrix-ops-3.almd:363:26
  in call to list.len()
  here: let ncols = list.len(list.first(m)) ?? 0
  hint: the argument is an Option[List[Int]] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
    |
363 |     let ncols = list.len(list.first(m)) ?? 0
    |                          ^^^^^^^^^^^^^
error[E034]: operator '??' requires Option or Result type but got Int
  --> /tmp/dojo-matrix-ops-3.almd:363:44
  in operator ??
  here: let ncols = list.len(list.first(m)) ?? 0
  hint: Use '??' only on Option[T] or Result[T, E] values
    |
363 |     let ncols = list.len(list.first(m)) ?? 0
    |                                            ^
error[E005]: argument 'i' expects Int but got Option[Int]
  --> /tmp/dojo-matrix-ops-3.almd:381:32
  in call to list.get()
  here: acc + x * (list.get(col_b, idx) ?? 0)
  hint: the argument is an Option[Int] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
    |
381 |     acc + x * (list.get(col_b, idx) ?? 0)
    |                                ^^^
error[E005]: argument 'xs' expects List[A] but got Option[List[Int]]
  --> /tmp/dojo-matrix-ops-3.almd:395:26
  in call to list.len()
  here: let ncols = list.len(list.first(m)) ?? 0
  hint: the argument is an Option[List[Int]] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
    |
395 |     let ncols = list.len(list.first(m)) ?? 0
    |                          ^^^^^^^^^^^^^
error[E034]: operator '??' requires Option or Result type but got Int
  --> /tmp/dojo-matrix-ops-3.almd:395:44
  in operator ??
  here: let ncols = list.len(list.first(m)) ?? 0
  hint: Use '??' only on Option[T] or Result[T, E] values
    |
395 |     let ncols = list.len(list.first(m)) ?? 0
    |                                            ^
error[E005]: argument 'i' expects Int but got Option[Int]
  --> /tmp/dojo-matrix-ops-3.almd:413:32
  in call to list.get()
  here: acc + x * (list.get(col_b, idx) ?? 0)
  hint: the argument is an Option[Int] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
    |
413 |     acc + x * (list.get(col_b, idx) ?? 0)
    |                                ^^^
error[E005]: argument 'xs' expects List[A] but got Option[List[Int]]
  --> /tmp/dojo-matrix-ops-3.almd:427:26
  in call to list.len()
  here: let ncols = list.len(list.first(m)) ?? 0
  hint: the argument is an Option[List[Int]] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
    |
427 |     let ncols = list.len(list.first(m)) ?? 0
    |                          ^^^^^^^^^^^^^
error[E034]: operator '??' requires Option or Result type but got Int
  --> /tmp/dojo-matrix-ops-3.almd:427:44
  in operator ??
  here: let ncols = list.len(list.first(m)) ?? 0
  hint: Use '??' only on Option[T] or Result[T, E] values
    |
427 |     let ncols = list.len(list.first(m)) ?? 0
    |                                            ^
error[E005]: argument 'i' expects Int but got Option[Int]
  --> /tmp/dojo-matrix-ops-3.almd:445:32
  in call to list.get()
  here: acc + x * (list.get(col_b, idx) ?? 0)
  hint: the argument is an Option[Int] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
    |
445 |     acc + x * (list.get(col_b, idx) ?? 0)
    |                                ^^^
error[E005]: argument 'xs' expects List[A] but got Option[List[Int]]
  --> /tmp/dojo-matrix-ops-3.almd:459:26
  in call to list.len()
  here: let ncols = list.len(list.first(m)) ?? 0
  hint: the argument is an Option[List[Int]] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
    |
459 |     let ncols = list.len(list.first(m)) ?? 0
    |                          ^^^^^^^^^^^^^
error[E034]: operator '??' requires Option or Result type but got Int
  --> /tmp/dojo-matrix-ops-3.almd:459:44
  in operator ??
  here: let ncols = list.len(list.first(m)) ?? 0
  hint: Use '??' only on Option[T] or Result[T, E] values
    |
459 |     let ncols = list.len(list.first(m)) ?? 0
    |                                            ^
error[E005]: argument 'i' expects Int but got Option[Int]
  --> /tmp/dojo-matrix-ops-3.almd:477:32
  in call to list.get()
  here: acc + x * (list.get(col_b, idx) ?? 0)
  hint: the argument is an Option[Int] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
    |
477 |     acc + x * (list.get(col_b, idx) ?? 0)
    |                                ^^^

104 error(s) found
FAILED: /tmp/dojo-matrix-ops-3.almd
  parse error: Expected expression at line 4:51 (got Arrow '->')
  parse error: Expected expression at line 36:51 (got Arrow '->')
  parse error: Expected expression at line 68:51 (got Arrow '->')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-matrix-ops-3.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
