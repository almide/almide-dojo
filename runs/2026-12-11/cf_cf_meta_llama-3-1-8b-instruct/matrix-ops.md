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
      list.get(b, list.index_of(a, row_a)) ?? [0] -> [0] -> x + list.get(b, list.index_of(a, row_a)) -> [0] -> [0] -> x
    })
  })
}

fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
  if list.is_empty(m) then [] else {
    let ncols = list.len(list.first(m)) -> [0] -> [0]
    list.range(0, ncols) -> (col_idx) => {
      list.map(m, (row) => {
        list.get(row, col_idx) ?? 0
      })
    }
  }
}

fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
  list.map(m, (row) => {
    list.map(row, (x) => x * s)
  })
}

fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
  list.fold(row_a, 0, (acc, x) => acc + x * list.get(col_b, list.index_of(row_a, x)) -> [0] -> [0])
}
```

**Diagnostic:**

```
error: Expected expression at line 4:51 (got Arrow '->')
  --> /tmp/dojo-matrix-ops-0.almd:4:51
  here: list.get(b, list.index_of(a, row_a)) ?? [0] -> [0] -> x + list.get(b, list.index_of(a, row_a)) -> [0] -> [0] -> x
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
  |
4 |       list.get(b, list.index_of(a, row_a)) ?? [0] -> [0] -> x + list.get(b, list.index_of(a, row_a)) -> [0] -> [0] -> x
  |                                                   ^
error: Expected expression at line 11:41 (got Arrow '->')
  --> /tmp/dojo-matrix-ops-0.almd:11:41
  here: let ncols = list.len(list.first(m)) -> [0] -> [0]
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
11 |     let ncols = list.len(list.first(m)) -> [0] -> [0]
   |                                         ^
error: Expected expression at line 12:26 (got Arrow '->')
  --> /tmp/dojo-matrix-ops-0.almd:12:26
  here: list.range(0, ncols) -> (col_idx) => {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
12 |     list.range(0, ncols) -> (col_idx) => {
   |                          ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 18:1 (got RBrace '}')
  --> /tmp/dojo-matrix-ops-0.almd:18:1
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
18 | }
   | ^
error: Expected ')' to close function call opened at line 27:12
  --> /tmp/dojo-matrix-ops-0.almd:27:86
  here: list.fold(row_a, 0, (acc, x) => acc + x * list.get(col_b, list.index_of(row_a, x)) -> [0] -> [0])
  hint: Add ')' or check for a missing delimiter inside the function call
   |
27 |   list.fold(row_a, 0, (acc, x) => acc + x * list.get(col_b, list.index_of(row_a, x)) -> [0] -> [0])
   |            --------------- '(' opened here
   |
27 |   list.fold(row_a, 0, (acc, x) => acc + x * list.get(col_b, list.index_of(row_a, x)) -> [0] -> [0])
   |                                                                                      ^^
error[E005]: argument 'i' expects Int but got Option[Int]
  --> /tmp/dojo-matrix-ops-0.almd:4:19
  in call to list.get()
  here: list.get(b, list.index_of(a, row_a)) ?? [0] -> [0] -> x + list.get(b, list.index_of(a, row_a)) -> [0] -> [0] -> x
  hint: the argument is an Option[Int] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
  |
4 |       list.get(b, list.index_of(a, row_a)) ?? [0] -> [0] -> x + list.get(b, list.index_of(a, row_a)) -> [0] -> [0] -> x
  |                   ^^^^^^^^^^^^^^^^^^^^^^^
error[E005]: argument 'xs' expects List[A] but got Option[List[Int]]
  --> /tmp/dojo-matrix-ops-0.almd:11:26
  in call to list.len()
  here: let ncols = list.len(list.first(m)) -> [0] -> [0]
  hint: the argument is an Option[List[Int]] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
   |
11 |     let ncols = list.len(list.first(m)) -> [0] -> [0]
   |                          ^^^^^^^^^^^^^
error[E003]: undefined variable 'col_idx'
  --> /tmp/dojo-matrix-ops-0.almd:14:23
  in variable col_idx
  here: list.get(row, col_idx) ?? 0
  hint: Check the variable name
   |
14 |         list.get(row, col_idx) ?? 0
   |                       ^^^^^^^
error[E001]: type mismatch in fn 'mat_add': expected List[List[Int]] but got List[List[Unit]]
  --> /tmp/dojo-matrix-ops-0.almd:2:11
  in fn 'mat_add'
  here: list.map(a, (row_a) => {
  hint: Fix the expression type or change the expected type
  |
2 |   list.map(a, (row_a) => {
  |           ^
error[E001]: type mismatch in fn 'mat_transpose': expected List[List[Int]] but got List[Int]
  --> /tmp/dojo-matrix-ops-0.almd:10:28
  in fn 'mat_transpose'
  here: if list.is_empty(m) then [] else {
  hint: Fix the expression type or change the expected type
   |
10 |   if list.is_empty(m) then [] else {
   |                            ^
error[E001]: type mismatch in fn 'mat_dot_row': expected Int but got Unit
  --> /tmp/dojo-matrix-ops-0.almd:26:61
  in fn 'mat_dot_row'
  here: fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
  hint: Fix the expression type or change the expected type
  try:
      // fn body ends with a statement (returns Unit); add a final expression that evaluates to Int:
      //   let tmp = <computation>
      //   tmp                            // <-- the returned value
      // Or inline:
      //   <expression>                   // must have type Int
   |
26 | fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
   |                                                             ^

11 error(s) found
FAILED: /tmp/dojo-matrix-ops-0.almd
  parse error: Expected expression at line 4:51 (got Arrow '->')
  parse error: Expected expression at line 11:41 (got Arrow '->')
  parse error: Expected expression at line 12:26 (got Arrow '->')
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
      list.get(b, list.index_of(a, row_a)) ?? 0 + x
    })
  })
}

fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
  if list.is_empty(m) then [] else {
    let ncols = list.len(list.first(m)) ?? 0
    list.range(0, ncols) -> (col_idx) => {
      list.map(m, (row) => {
        list.get(row, col_idx) ?? 0
      })
    }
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
error: Expected expression at line 12:26 (got Arrow '->')
  --> /tmp/dojo-matrix-ops-1.almd:12:26
  here: list.range(0, ncols) -> (col_idx) => {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
12 |     list.range(0, ncols) -> (col_idx) => {
   |                          ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 18:1 (got RBrace '}')
  --> /tmp/dojo-matrix-ops-1.almd:18:1
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
18 | }
   | ^
error[E005]: argument 'i' expects Int but got Option[Int]
  --> /tmp/dojo-matrix-ops-1.almd:4:19
  in call to list.get()
  here: list.get(b, list.index_of(a, row_a)) ?? 0 + x
  hint: the argument is an Option[Int] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
  |
4 |       list.get(b, list.index_of(a, row_a)) ?? 0 + x
  |                   ^^^^^^^^^^^^^^^^^^^^^^^
error: operator '+' requires numeric, String, or List types but got List[Int] and Int
  --> /tmp/dojo-matrix-ops-1.almd:4:51
  in operator +
  here: list.get(b, list.index_of(a, row_a)) ?? 0 + x
  hint: Use + with numeric types, String, List, or Bytes
  |
4 |       list.get(b, list.index_of(a, row_a)) ?? 0 + x
  |                                                   ^
error[E005]: argument 'xs' expects List[A] but got Option[List[Int]]
  --> /tmp/dojo-matrix-ops-1.almd:11:26
  in call to list.len()
  here: let ncols = list.len(list.first(m)) ?? 0
  hint: the argument is an Option[List[Int]] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
   |
11 |     let ncols = list.len(list.first(m)) ?? 0
   |                          ^^^^^^^^^^^^^
error[E034]: operator '??' requires Option or Result type but got Int
  --> /tmp/dojo-matrix-ops-1.almd:11:44
  in operator ??
  here: let ncols = list.len(list.first(m)) ?? 0
  hint: Use '??' only on Option[T] or Result[T, E] values
   |
11 |     let ncols = list.len(list.first(m)) ?? 0
   |                                            ^
error[E003]: undefined variable 'col_idx'
  --> /tmp/dojo-matrix-ops-1.almd:14:23
  in variable col_idx
  here: list.get(row, col_idx) ?? 0
  hint: Check the variable name
   |
14 |         list.get(row, col_idx) ?? 0
   |                       ^^^^^^^
error[E005]: argument 'i' expects Int but got Option[Int]
  --> /tmp/dojo-matrix-ops-1.almd:27:61
  in call to list.get()
  here: list.fold(row_a, 0, (acc, x) => acc + x * list.get(col_b, list.index_of(row_a, x)) ?? 0)
  hint: the argument is an Option[Int] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
   |
27 |   list.fold(row_a, 0, (acc, x) => acc + x * list.get(col_b, list.index_of(row_a, x)) ?? 0)
   |                                                             ^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-1.almd:4:47
  in ?? fallback
  here: list.get(b, list.index_of(a, row_a)) ?? 0 + x
  hint: Fix the expression type or change the expected type
  |
4 |       list.get(b, list.index_of(a, row_a)) ?? 0 + x
  |                                               ^
error[E001]: type mismatch in fn 'mat_add': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-1.almd:2:11
  in fn 'mat_add'
  here: list.map(a, (row_a) => {
  hint: Fix the expression type or change the expected type
  |
2 |   list.map(a, (row_a) => {
  |           ^
error[E001]: type mismatch in fn 'mat_transpose': expected List[List[Int]] but got List[Int]
  --> /tmp/dojo-matrix-ops-1.almd:10:28
  in fn 'mat_transpose'
  here: if list.is_empty(m) then [] else {
  hint: Fix the expression type or change the expected type
   |
10 |   if list.is_empty(m) then [] else {
   |                            ^

11 error(s) found
FAILED: /tmp/dojo-matrix-ops-1.almd
  parse error: Expected expression at line 12:26 (got Arrow '->')
  parse error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 18:1 (got RBrace '}')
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
      list.get(b, list.index_of(a, row_a)) ?? 0 + x
    })
  })
}

fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
  if list.is_empty(m) then [] else {
    let ncols = list.len(list.first(m)) ?? 0
    list.range(0, ncols) -> (col_idx) => {
      list.map(m, (row) => {
        list.get(row, col_idx) ?? 0
      })
    }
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

fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
  if list.is_empty(m) then [] else {
    let ncols = list.len(list.first(m)) ?? 0
    list.range(0, ncols) -> (col_idx) => {
      list.map(m, (row) => {
        list.get(row, col_idx) ?? 0
      })
    }
  }
}

fn mat_add(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = {
  if list.is_empty(a) || list.is_empty(b) then [] else {
    let rows = list.len(a)
    let cols = list.len(list.first(a))
    list.range(0, rows) -> (row_idx) => {
      list.range(0, cols) -> (col_idx) => {
        list.get(a, row_idx) ?? 0 + list.get(b, row_idx) ?? 0
      }
    }
  }
}
```

**Diagnostic:**

```
error: Expected expression at line 12:26 (got Arrow '->')
  --> /tmp/dojo-matrix-ops-2.almd:12:26
  here: list.range(0, ncols) -> (col_idx) => {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
12 |     list.range(0, ncols) -> (col_idx) => {
   |                          ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 18:1 (got RBrace '}')
  --> /tmp/dojo-matrix-ops-2.almd:18:1
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
18 | }
   | ^
error: Expected expression at line 33:26 (got Arrow '->')
  --> /tmp/dojo-matrix-ops-2.almd:33:26
  here: list.range(0, ncols) -> (col_idx) => {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
33 |     list.range(0, ncols) -> (col_idx) => {
   |                          ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 39:1 (got RBrace '}')
  --> /tmp/dojo-matrix-ops-2.almd:39:1
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
39 | }
   | ^
error: '||' is not valid in Almide
  --> /tmp/dojo-matrix-ops-2.almd:42:23
  in operator
  here: if list.is_empty(a) || list.is_empty(b) then [] else {
  hint: Use 'or' for logical OR. Example: if a or b then ...
  try:
      a or b
   |
42 |   if list.is_empty(a) || list.is_empty(b) then [] else {
   |                       ^^
error: Expected expression at line 45:25 (got Arrow '->')
  --> /tmp/dojo-matrix-ops-2.almd:45:25
  here: list.range(0, rows) -> (row_idx) => {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
45 |     list.range(0, rows) -> (row_idx) => {
   |                         ^
error: Expected expression at line 46:27 (got Arrow '->')
  --> /tmp/dojo-matrix-ops-2.almd:46:27
  here: list.range(0, cols) -> (col_idx) => {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
46 |       list.range(0, cols) -> (col_idx) => {
   |                           ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 50:3 (got RBrace '}')
  --> /tmp/dojo-matrix-ops-2.almd:50:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
50 |   }
   |   ^
error[E012]: duplicate function 'mat_transpose'
  at line 30
  in fn mat_transpose
  here: fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
   |
 9 | fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
   | ---------------------------------------- first definition of 'mat_transpose' here
...
30 | fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
   | ^
error[E012]: duplicate function 'mat_add'
  at line 41
  in fn mat_add
  here: fn mat_add(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
   |
 1 | fn mat_add(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = {
   | ---------------------------------- first definition of 'mat_add' here
...
41 | fn mat_add(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = {
   | ^
error[E005]: argument 'i' expects Int but got Option[Int]
  --> /tmp/dojo-matrix-ops-2.almd:4:19
  in call to list.get()
  here: list.get(b, list.index_of(a, row_a)) ?? 0 + x
  hint: the argument is an Option[Int] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
  |
4 |       list.get(b, list.index_of(a, row_a)) ?? 0 + x
  |                   ^^^^^^^^^^^^^^^^^^^^^^^
error: operator '+' requires numeric, String, or List types but got List[Int] and Int
  --> /tmp/dojo-matrix-ops-2.almd:4:51
  in operator +
  here: list.get(b, list.index_of(a, row_a)) ?? 0 + x
  hint: Use + with numeric types, String, List, or Bytes
  |
4 |       list.get(b, list.index_of(a, row_a)) ?? 0 + x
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
error[E003]: undefined variable 'col_idx'
  --> /tmp/dojo-matrix-ops-2.almd:14:23
  in variable col_idx
  here: list.get(row, col_idx) ?? 0
  hint: Check the variable name
   |
14 |         list.get(row, col_idx) ?? 0
   |                       ^^^^^^^
error[E005]: argument 'i' expects Int but got Option[Int]
  --> /tmp/dojo-matrix-ops-2.almd:27:61
  in call to list.get()
  here: list.fold(row_a, 0, (acc, x) => acc + x * list.get(col_b, list.index_of(row_a, x)) ?? 0)
  hint: the argument is an Option[Int] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
   |
27 |   list.fold(row_a, 0, (acc, x) => acc + x * list.get(col_b, list.index_of(row_a, x)) ?? 0)
   |                                                             ^^^^^^^^^^^^^^^^^^^^^^^
error[E005]: argument 'xs' expects List[A] but got Option[List[Int]]
  --> /tmp/dojo-matrix-ops-2.almd:32:26
  in call to list.len()
  here: let ncols = list.len(list.first(m)) ?? 0
  hint: the argument is an Option[List[Int]] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
   |
32 |     let ncols = list.len(list.first(m)) ?? 0
   |                          ^^^^^^^^^^^^^
error[E034]: operator '??' requires Option or Result type but got Int
  --> /tmp/dojo-matrix-ops-2.almd:32:44
  in operator ??
  here: let ncols = list.len(list.first(m)) ?? 0
  hint: Use '??' only on Option[T] or Result[T, E] values
   |
32 |     let ncols = list.len(list.first(m)) ?? 0
   |                                            ^
error[E003]: undefined variable 'col_idx'
  --> /tmp/dojo-matrix-ops-2.almd:35:23
  in variable col_idx
  here: list.get(row, col_idx) ?? 0
  hint: Check the variable name
   |
35 |         list.get(row, col_idx) ?? 0
   |                       ^^^^^^^
error[E005]: argument 'xs' expects List[A] but got Option[List[Int]]
  --> /tmp/dojo-matrix-ops-2.almd:44:25
  in call to list.len()
  here: let cols = list.len(list.first(a))
  hint: the argument is an Option[List[Int]] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
   |
44 |     let cols = list.len(list.first(a))
   |                         ^^^^^^^^^^^^^
error[E003]: undefined variable 'row_idx'
  --> /tmp/dojo-matrix-ops-2.almd:47:21
  in variable row_idx
  here: list.get(a, row_idx) ?? 0 + list.get(b, row_idx) ?? 0
  hint: Check the variable name
   |
47 |         list.get(a, row_idx) ?? 0 + list.get(b, row_idx) ?? 0
   |                     ^^^^^^^
error[E003]: undefined variable 'row_idx'
  --> /tmp/dojo-matrix-ops-2.almd:47:49
  in variable row_idx
  here: list.get(a, row_idx) ?? 0 + list.get(b, row_idx) ?? 0
  hint: Check the variable name
   |
47 |         list.get(a, row_idx) ?? 0 + list.get(b, row_idx) ?? 0
   |                                                 ^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:4:47
  in ?? fallback
  here: list.get(b, list.index_of(a, row_a)) ?? 0 + x
  hint: Fix the expression type or change the expected type
  |
4 |       list.get(b, list.index_of(a, row_a)) ?? 0 + x
  |                                               ^
error[E001]: type mismatch in fn 'mat_add': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-2.almd:2:11
  in fn 'mat_add'
  here: list.map(a, (row_a) => {
  hint: Fix the expression type or change the expected type
  |
2 |   list.map(a, (row_a) => {
  |           ^
error[E001]: type mismatch in fn 'mat_transpose': expected List[List[Int]] but got List[Int]
  --> /tmp/dojo-matrix-ops-2.almd:10:28
  in fn 'mat_transpose'
  here: if list.is_empty(m) then [] else {
  hint: Fix the expression type or change the expected type
   |
10 |   if list.is_empty(m) then [] else {
   |                            ^
error[E001]: type mismatch in fn 'mat_transpose': expected List[List[Int]] but got List[Int]
  --> /tmp/dojo-matrix-ops-2.almd:31:28
  in fn 'mat_transpose'
  here: if list.is_empty(m) then [] else {
  hint: Fix the expression type or change the expected type
   |
31 |   if list.is_empty(m) then [] else {
   |                            ^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:47:33
  in ?? fallback
  here: list.get(a, row_idx) ?? 0 + list.get(b, row_idx) ?? 0
  hint: Fix the expression type or change the expected type
   |
47 |         list.get(a, row_idx) ?? 0 + list.get(b, row_idx) ?? 0
   |                                 ^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-2.almd:47:61
  in ?? fallback
  here: list.get(a, row_idx) ?? 0 + list.get(b, row_idx) ?? 0
  hint: Fix the expression type or change the expected type
   |
47 |         list.get(a, row_idx) ?? 0 + list.get(b, row_idx) ?? 0
   |                                                             ^
error[E001]: type mismatch in fn 'mat_add': expected List[List[Int]] but got List[Int]
  --> /tmp/dojo-matrix-ops-2.almd:42:48
  in fn 'mat_add'
  here: if list.is_empty(a) || list.is_empty(b) then [] else {
  hint: Fix the expression type or change the expected type
   |
42 |   if list.is_empty(a) || list.is_empty(b) then [] else {
   |                                                ^

29 error(s) found
FAILED: /tmp/dojo-matrix-ops-2.almd
  parse error: Expected expression at line 12:26 (got Arrow '->')
  parse error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 18:1 (got RBrace '}')
  parse error: Expected expression at line 33:26 (got Arrow '->')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-matrix-ops-2.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 4 (FAIL)

```almide
fn mat_add(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = {
  if list.is_empty(a) || list.is_empty(b) then [] else {
    let rows = list.len(a)
    let cols = list.len(list.first(a))
    list.range(0, rows) -> (row_idx) => {
      list.range(0, cols) -> (col_idx) => {
        list.get(a, row_idx) ?? 0 + list.get(b, row_idx) ?? 0
      }
    }
  }
}

fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
  if list.is_empty(m) then [] else {
    let ncols = list.len(list.first(m))
    list.range(0, ncols) -> (col_idx) => {
      list.map(m, (row) => {
        list.get(row, col_idx) ?? 0
      })
    }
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

fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
  if list.is_empty(m) then [] else {
    let ncols = list.len(list.first(m))
    list.range(0, ncols) -> (col_idx) => {
      list.map(m, (row) => {
        list.get(row, col_idx) ?? 0
      })
    }
  }
}

fn mat_add(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = {
  if list.is_empty(a) || list.is_empty(b) then [] else {
    let rows = list.len(a)
    let cols = list.len(list.first(a))
    list.range(0, rows) -> (row_idx) => {
      list.range(0, cols) -> (col_idx) => {
        list.get(a, row_idx) ?? 0 + list.get(b, row_idx) ?? 0
      }
    }
  }
}

fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
  if list.is_empty(m) then [] else {
    let ncols = list.len(list.first(m))
    list.range(0, ncols) -> (col_idx) => {
      list.map(m, (row) => {
        list.get(row, col_idx) ?? 0
      })
    }
  }
}

fn mat_add(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = {
  list.map(a, (row_a) => {
    list.map(row_a, (x) => {
      list.get(b, list.index_of(a, row_a)) ?? 0 + x
    })
  })
}

fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
  if list.is_empty(m) then [] else {
    let ncols = list.len(list.first(m)) ?? 0
    list.range(0, ncols) -> (col_idx) => {
      list.map(m, (row) => {
        list.get(row, col_idx) ?? 0
      })
    }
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
error: '||' is not valid in Almide
  --> /tmp/dojo-matrix-ops-3.almd:2:23
  in operator
  here: if list.is_empty(a) || list.is_empty(b) then [] else {
  hint: Use 'or' for logical OR. Example: if a or b then ...
  try:
      a or b
  |
2 |   if list.is_empty(a) || list.is_empty(b) then [] else {
  |                       ^^
error: Expected expression at line 5:25 (got Arrow '->')
  --> /tmp/dojo-matrix-ops-3.almd:5:25
  here: list.range(0, rows) -> (row_idx) => {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
  |
5 |     list.range(0, rows) -> (row_idx) => {
  |                         ^
error: Expected expression at line 6:27 (got Arrow '->')
  --> /tmp/dojo-matrix-ops-3.almd:6:27
  here: list.range(0, cols) -> (col_idx) => {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
  |
6 |       list.range(0, cols) -> (col_idx) => {
  |                           ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 10:3 (got RBrace '}')
  --> /tmp/dojo-matrix-ops-3.almd:10:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
10 |   }
   |   ^
error: Expected expression at line 16:26 (got Arrow '->')
  --> /tmp/dojo-matrix-ops-3.almd:16:26
  here: list.range(0, ncols) -> (col_idx) => {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
16 |     list.range(0, ncols) -> (col_idx) => {
   |                          ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 22:1 (got RBrace '}')
  --> /tmp/dojo-matrix-ops-3.almd:22:1
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
22 | }
   | ^
error: Expected expression at line 37:26 (got Arrow '->')
  --> /tmp/dojo-matrix-ops-3.almd:37:26
  here: list.range(0, ncols) -> (col_idx) => {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
37 |     list.range(0, ncols) -> (col_idx) => {
   |                          ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 43:1 (got RBrace '}')
  --> /tmp/dojo-matrix-ops-3.almd:43:1
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
43 | }
   | ^
error: '||' is not valid in Almide
  --> /tmp/dojo-matrix-ops-3.almd:46:23
  in operator
  here: if list.is_empty(a) || list.is_empty(b) then [] else {
  hint: Use 'or' for logical OR. Example: if a or b then ...
  try:
      a or b
   |
46 |   if list.is_empty(a) || list.is_empty(b) then [] else {
   |                       ^^
error: Expected expression at line 49:25 (got Arrow '->')
  --> /tmp/dojo-matrix-ops-3.almd:49:25
  here: list.range(0, rows) -> (row_idx) => {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
49 |     list.range(0, rows) -> (row_idx) => {
   |                         ^
error: Expected expression at line 50:27 (got Arrow '->')
  --> /tmp/dojo-matrix-ops-3.almd:50:27
  here: list.range(0, cols) -> (col_idx) => {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
50 |       list.range(0, cols) -> (col_idx) => {
   |                           ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 54:3 (got RBrace '}')
  --> /tmp/dojo-matrix-ops-3.almd:54:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
54 |   }
   |   ^
error: Expected expression at line 60:26 (got Arrow '->')
  --> /tmp/dojo-matrix-ops-3.almd:60:26
  here: list.range(0, ncols) -> (col_idx) => {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
60 |     list.range(0, ncols) -> (col_idx) => {
   |                          ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 66:1 (got RBrace '}')
  --> /tmp/dojo-matrix-ops-3.almd:66:1
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
66 | }
   | ^
error: Expected expression at line 79:26 (got Arrow '->')
  --> /tmp/dojo-matrix-ops-3.almd:79:26
  here: list.range(0, ncols) -> (col_idx) => {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
79 |     list.range(0, ncols) -> (col_idx) => {
   |                          ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 85:1 (got RBrace '}')
  --> /tmp/dojo-matrix-ops-3.almd:85:1
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
85 | }
   | ^
error[E012]: duplicate function 'mat_transpose'
  at line 34
  in fn mat_transpose
  here: fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
   |
13 | fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
   | ---------------------------------------- first definition of 'mat_transpose' here
...
34 | fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
   | ^
error[E012]: duplicate function 'mat_add'
  at line 45
  in fn mat_add
  here: fn mat_add(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
   |
 1 | fn mat_add(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = {
   | ---------------------------------- first definition of 'mat_add' here
...
45 | fn mat_add(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = {
   | ^
error[E012]: duplicate function 'mat_transpose'
  at line 57
  in fn mat_transpose
  here: fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
   |
13 | fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
   | ---------------------------------------- first definition of 'mat_transpose' here
...
57 | fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
   | ^
error[E012]: duplicate function 'mat_add'
  at line 68
  in fn mat_add
  here: fn mat_add(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
   |
 1 | fn mat_add(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = {
   | ---------------------------------- first definition of 'mat_add' here
...
68 | fn mat_add(a: List[List[Int]], b: List[List[Int]]) -> List[List[Int]] = {
   | ^
error[E012]: duplicate function 'mat_transpose'
  at line 76
  in fn mat_transpose
  here: fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
   |
13 | fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
   | ---------------------------------------- first definition of 'mat_transpose' here
...
76 | fn mat_transpose(m: List[List[Int]]) -> List[List[Int]] = {
   | ^
error[E012]: duplicate function 'mat_scale'
  at line 87
  in fn mat_scale
  here: fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
   |
24 | fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
   | ------------------------------------ first definition of 'mat_scale' here
...
87 | fn mat_scale(m: List[List[Int]], s: Int) -> List[List[Int]] = {
   | ^
error[E012]: duplicate function 'mat_dot_row'
  at line 93
  in fn mat_dot_row
  here: fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
   |
30 | fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
   | -------------------------------------- first definition of 'mat_dot_row' here
...
93 | fn mat_dot_row(row_a: List[Int], col_b: List[Int]) -> Int = {
   | ^
error[E005]: argument 'xs' expects List[A] but got Option[List[Int]]
  --> /tmp/dojo-matrix-ops-3.almd:4:25
  in call to list.len()
  here: let cols = list.len(list.first(a))
  hint: the argument is an Option[List[Int]] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
  |
4 |     let cols = list.len(list.first(a))
  |                         ^^^^^^^^^^^^^
error[E003]: undefined variable 'row_idx'
  --> /tmp/dojo-matrix-ops-3.almd:7:21
  in variable row_idx
  here: list.get(a, row_idx) ?? 0 + list.get(b, row_idx) ?? 0
  hint: Check the variable name
  |
7 |         list.get(a, row_idx) ?? 0 + list.get(b, row_idx) ?? 0
  |                     ^^^^^^^
error[E003]: undefined variable 'row_idx'
  --> /tmp/dojo-matrix-ops-3.almd:7:49
  in variable row_idx
  here: list.get(a, row_idx) ?? 0 + list.get(b, row_idx) ?? 0
  hint: Check the variable name
  |
7 |         list.get(a, row_idx) ?? 0 + list.get(b, row_idx) ?? 0
  |                                                 ^^^^^^^
error[E005]: argument 'xs' expects List[A] but got Option[List[Int]]
  --> /tmp/dojo-matrix-ops-3.almd:15:26
  in call to list.len()
  here: let ncols = list.len(list.first(m))
  hint: the argument is an Option[List[Int]] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
   |
15 |     let ncols = list.len(list.first(m))
   |                          ^^^^^^^^^^^^^
error[E003]: undefined variable 'col_idx'
  --> /tmp/dojo-matrix-ops-3.almd:18:23
  in variable col_idx
  here: list.get(row, col_idx) ?? 0
  hint: Check the variable name
   |
18 |         list.get(row, col_idx) ?? 0
   |                       ^^^^^^^
error[E005]: argument 'i' expects Int but got Option[Int]
  --> /tmp/dojo-matrix-ops-3.almd:31:61
  in call to list.get()
  here: list.fold(row_a, 0, (acc, x) => acc + x * list.get(col_b, list.index_of(row_a, x)) ?? 0)
  hint: the argument is an Option[Int] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
   |
31 |   list.fold(row_a, 0, (acc, x) => acc + x * list.get(col_b, list.index_of(row_a, x)) ?? 0)
   |                                                             ^^^^^^^^^^^^^^^^^^^^^^^
error[E005]: argument 'xs' expects List[A] but got Option[List[Int]]
  --> /tmp/dojo-matrix-ops-3.almd:36:26
  in call to list.len()
  here: let ncols = list.len(list.first(m))
  hint: the argument is an Option[List[Int]] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
   |
36 |     let ncols = list.len(list.first(m))
   |                          ^^^^^^^^^^^^^
error[E003]: undefined variable 'col_idx'
  --> /tmp/dojo-matrix-ops-3.almd:39:23
  in variable col_idx
  here: list.get(row, col_idx) ?? 0
  hint: Check the variable name
   |
39 |         list.get(row, col_idx) ?? 0
   |                       ^^^^^^^
error[E005]: argument 'xs' expects List[A] but got Option[List[Int]]
  --> /tmp/dojo-matrix-ops-3.almd:48:25
  in call to list.len()
  here: let cols = list.len(list.first(a))
  hint: the argument is an Option[List[Int]] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
   |
48 |     let cols = list.len(list.first(a))
   |                         ^^^^^^^^^^^^^
error[E003]: undefined variable 'row_idx'
  --> /tmp/dojo-matrix-ops-3.almd:51:21
  in variable row_idx
  here: list.get(a, row_idx) ?? 0 + list.get(b, row_idx) ?? 0
  hint: Check the variable name
   |
51 |         list.get(a, row_idx) ?? 0 + list.get(b, row_idx) ?? 0
   |                     ^^^^^^^
error[E003]: undefined variable 'row_idx'
  --> /tmp/dojo-matrix-ops-3.almd:51:49
  in variable row_idx
  here: list.get(a, row_idx) ?? 0 + list.get(b, row_idx) ?? 0
  hint: Check the variable name
   |
51 |         list.get(a, row_idx) ?? 0 + list.get(b, row_idx) ?? 0
   |                                                 ^^^^^^^
error[E005]: argument 'xs' expects List[A] but got Option[List[Int]]
  --> /tmp/dojo-matrix-ops-3.almd:59:26
  in call to list.len()
  here: let ncols = list.len(list.first(m))
  hint: the argument is an Option[List[Int]] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
   |
59 |     let ncols = list.len(list.first(m))
   |                          ^^^^^^^^^^^^^
error[E003]: undefined variable 'col_idx'
  --> /tmp/dojo-matrix-ops-3.almd:62:23
  in variable col_idx
  here: list.get(row, col_idx) ?? 0
  hint: Check the variable name
   |
62 |         list.get(row, col_idx) ?? 0
   |                       ^^^^^^^
error[E005]: argument 'i' expects Int but got Option[Int]
  --> /tmp/dojo-matrix-ops-3.almd:71:19
  in call to list.get()
  here: list.get(b, list.index_of(a, row_a)) ?? 0 + x
  hint: the argument is an Option[Int] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
   |
71 |       list.get(b, list.index_of(a, row_a)) ?? 0 + x
   |                   ^^^^^^^^^^^^^^^^^^^^^^^
error: operator '+' requires numeric, String, or List types but got List[Int] and Int
  --> /tmp/dojo-matrix-ops-3.almd:71:51
  in operator +
  here: list.get(b, list.index_of(a, row_a)) ?? 0 + x
  hint: Use + with numeric types, String, List, or Bytes
   |
71 |       list.get(b, list.index_of(a, row_a)) ?? 0 + x
   |                                                   ^
error[E005]: argument 'xs' expects List[A] but got Option[List[Int]]
  --> /tmp/dojo-matrix-ops-3.almd:78:26
  in call to list.len()
  here: let ncols = list.len(list.first(m)) ?? 0
  hint: the argument is an Option[List[Int]] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
   |
78 |     let ncols = list.len(list.first(m)) ?? 0
   |                          ^^^^^^^^^^^^^
error[E034]: operator '??' requires Option or Result type but got Int
  --> /tmp/dojo-matrix-ops-3.almd:78:44
  in operator ??
  here: let ncols = list.len(list.first(m)) ?? 0
  hint: Use '??' only on Option[T] or Result[T, E] values
   |
78 |     let ncols = list.len(list.first(m)) ?? 0
   |                                            ^
error[E003]: undefined variable 'col_idx'
  --> /tmp/dojo-matrix-ops-3.almd:81:23
  in variable col_idx
  here: list.get(row, col_idx) ?? 0
  hint: Check the variable name
   |
81 |         list.get(row, col_idx) ?? 0
   |                       ^^^^^^^
error[E005]: argument 'i' expects Int but got Option[Int]
  --> /tmp/dojo-matrix-ops-3.almd:94:61
  in call to list.get()
  here: list.fold(row_a, 0, (acc, x) => acc + x * list.get(col_b, list.index_of(row_a, x)) ?? 0)
  hint: the argument is an Option[Int] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
   |
94 |   list.fold(row_a, 0, (acc, x) => acc + x * list.get(col_b, list.index_of(row_a, x)) ?? 0)
   |                                                             ^^^^^^^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-3.almd:7:33
  in ?? fallback
  here: list.get(a, row_idx) ?? 0 + list.get(b, row_idx) ?? 0
  hint: Fix the expression type or change the expected type
  |
7 |         list.get(a, row_idx) ?? 0 + list.get(b, row_idx) ?? 0
  |                                 ^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-3.almd:7:61
  in ?? fallback
  here: list.get(a, row_idx) ?? 0 + list.get(b, row_idx) ?? 0
  hint: Fix the expression type or change the expected type
  |
7 |         list.get(a, row_idx) ?? 0 + list.get(b, row_idx) ?? 0
  |                                                             ^
error[E001]: type mismatch in fn 'mat_add': expected List[List[Int]] but got List[Int]
  --> /tmp/dojo-matrix-ops-3.almd:2:48
  in fn 'mat_add'
  here: if list.is_empty(a) || list.is_empty(b) then [] else {
  hint: Fix the expression type or change the expected type
  |
2 |   if list.is_empty(a) || list.is_empty(b) then [] else {
  |                                                ^
error[E001]: type mismatch in fn 'mat_transpose': expected List[List[Int]] but got List[Int]
  --> /tmp/dojo-matrix-ops-3.almd:14:28
  in fn 'mat_transpose'
  here: if list.is_empty(m) then [] else {
  hint: Fix the expression type or change the expected type
   |
14 |   if list.is_empty(m) then [] else {
   |                            ^
error[E001]: type mismatch in fn 'mat_transpose': expected List[List[Int]] but got List[Int]
  --> /tmp/dojo-matrix-ops-3.almd:35:28
  in fn 'mat_transpose'
  here: if list.is_empty(m) then [] else {
  hint: Fix the expression type or change the expected type
   |
35 |   if list.is_empty(m) then [] else {
   |                            ^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-3.almd:51:33
  in ?? fallback
  here: list.get(a, row_idx) ?? 0 + list.get(b, row_idx) ?? 0
  hint: Fix the expression type or change the expected type
   |
51 |         list.get(a, row_idx) ?? 0 + list.get(b, row_idx) ?? 0
   |                                 ^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-3.almd:51:61
  in ?? fallback
  here: list.get(a, row_idx) ?? 0 + list.get(b, row_idx) ?? 0
  hint: Fix the expression type or change the expected type
   |
51 |         list.get(a, row_idx) ?? 0 + list.get(b, row_idx) ?? 0
   |                                                             ^
error[E001]: type mismatch in fn 'mat_add': expected List[List[Int]] but got List[Int]
  --> /tmp/dojo-matrix-ops-3.almd:46:48
  in fn 'mat_add'
  here: if list.is_empty(a) || list.is_empty(b) then [] else {
  hint: Fix the expression type or change the expected type
   |
46 |   if list.is_empty(a) || list.is_empty(b) then [] else {
   |                                                ^
error[E001]: type mismatch in fn 'mat_transpose': expected List[List[Int]] but got List[Int]
  --> /tmp/dojo-matrix-ops-3.almd:58:28
  in fn 'mat_transpose'
  here: if list.is_empty(m) then [] else {
  hint: Fix the expression type or change the expected type
   |
58 |   if list.is_empty(m) then [] else {
   |                            ^
error[E001]: type mismatch in ?? fallback: expected List[Int] but got Int
  --> /tmp/dojo-matrix-ops-3.almd:71:47
  in ?? fallback
  here: list.get(b, list.index_of(a, row_a)) ?? 0 + x
  hint: Fix the expression type or change the expected type
   |
71 |       list.get(b, list.index_of(a, row_a)) ?? 0 + x
   |                                               ^
error[E001]: type mismatch in fn 'mat_add': expected List[List[Int]] but got List[List[List[Int]]]
  --> /tmp/dojo-matrix-ops-3.almd:69:11
  in fn 'mat_add'
  here: list.map(a, (row_a) => {
  hint: Fix the expression type or change the expected type
   |
69 |   list.map(a, (row_a) => {
   |           ^
error[E001]: type mismatch in fn 'mat_transpose': expected List[List[Int]] but got List[Int]
  --> /tmp/dojo-matrix-ops-3.almd:77:28
  in fn 'mat_transpose'
  here: if list.is_empty(m) then [] else {
  hint: Fix the expression type or change the expected type
   |
77 |   if list.is_empty(m) then [] else {
   |                            ^

54 error(s) found
FAILED: /tmp/dojo-matrix-ops-3.almd
  parse error: '||' is not valid in Almide
  parse error: Expected expression at line 5:25 (got Arrow '->')
  parse error: Expected expression at line 6:27 (got Arrow '->')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-matrix-ops-3.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
