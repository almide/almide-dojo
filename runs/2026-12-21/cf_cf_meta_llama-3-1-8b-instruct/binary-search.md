# binary-search

- **model**: `cf:@cf/meta/llama-3.1-8b-instruct`
- **state**: `measured`
- **success**: no
- **retries**: 3
- **category**: unknown

## Attempts

### Attempt 1 (FAIL)

```almide
fn binary_search(xs: List[Int], target: Int) -> Option[Int] = 
  match xs {
    some(x) => 
      match list.binary_search(xs, target) {
        some(i) => some(i)
        none => 
          if list.len(xs) == 1 then 
            list.get(xs, 0) ?? 0
          else 
            let mid = list.len(xs) / 2
            let left = list.drop(xs, mid)
            let right = list.drop_end(xs, mid)
            match binary_search(left, target) {
              some(i) => some(i + mid)
              none => binary_search(right, target)
            }
      }
    none => none
  }
```

**Diagnostic:**

```
error: 'let' is not an expression in Almide
  --> /tmp/dojo-binary-search-0.almd:10:13
  in let-in
  here: let mid = list.len(xs) / 2
  hint: A `let` is a statement, and Almide has no `let ... in`. To bind a temporary where a value is expected, use a block — its last expression is its value: `{ let x = expr; body }`
  try:
      {
          let x = 1
          x + 1
      }
   |
10 |             let mid = list.len(xs) / 2
   |             ^^^
error: Expected pattern at line 11:13 (got Let 'let')
  --> /tmp/dojo-binary-search-0.almd:11:13
  here: let left = list.drop(xs, mid)
  hint: Valid patterns: _, variable, Type(args), (a, b), [], [a, b], some(x), ok(x), err(x), none, true, false, 42, "text"
   |
11 |             let left = list.drop(xs, mid)
   |             ^

2 error(s) found
FAILED: /tmp/dojo-binary-search-0.almd
  parse error: 'let' is not an expression in Almide
  parse error: Expected pattern at line 11:13 (got Let 'let')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-binary-search-0.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (FAIL)

```almide
fn binary_search(xs: List[Int], target: Int) -> Option[Int] = 
  match xs {
    some(x) => 
      match list.binary_search(xs, target) {
        some(i) => some(i)
        none => 
          if list.len(xs) == 1 then 
            list.get(xs, 0) ?? 0
          else {
            let mid = list.len(xs) / 2
            let left = list.drop(xs, mid)
            let right = list.drop_end(xs, mid)
            match binary_search(left, target) {
              some(i) => some(i + mid)
              none => binary_search(right, target)
            }
          }
      }
    none => none
  }
```

**Diagnostic:**

```
error: pattern `some(..)` cannot match List[Int] — the subject is not an Option
  --> /tmp/dojo-binary-search-1.almd:2:9
  in match pattern
  here: match xs {
  hint: the value is already a plain List[Int]. If it comes from an effect-fn call, its `!` already unwrapped it — use the value directly, or replace the `!` with `?? <default>` on that call for a fallback
  |
2 |   match xs {
  |         ^^
error: pattern `none` cannot match List[Int] — the subject is not an Option
  --> /tmp/dojo-binary-search-1.almd:15:44
  in match pattern
  here: none => binary_search(right, target)
  hint: the value is already a plain List[Int]. If it comes from an effect-fn call, its `!` already unwrapped it — use the value directly, or replace the `!` with `?? <default>` on that call for a fallback
   |
15 |               none => binary_search(right, target)
   |                                            ^^^^^^
error[E001]: type mismatch in if branches: expected Option[Int] but got Int — Option[Int] is the declared return type, and the branch at line 13 produces it
  --> /tmp/dojo-binary-search-1.almd:8:29
  in if branches
  here: list.get(xs, 0) ?? 0
  hint: The place holds an Option: write `some(...)` around the value, or `none` when there is none
  |
8 |             list.get(xs, 0) ?? 0
  |                             ^^

3 error(s) found
FAILED: /tmp/dojo-binary-search-1.almd
Compile error for /tmp/dojo-binary-search-1.almd:
compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 3 (FAIL)

```almide
fn binary_search(xs: List[Int], target: Int) -> Option[Int] = 
  match xs {
    none => none
    some(x) => 
      match list.binary_search(xs, target) {
        some(i) => some(i)
        none => 
          if list.len(xs) == 1 then 
            list.get(xs, 0) ?? some(0)
          else {
            let mid = list.len(xs) / 2
            let left = list.drop(xs, mid)
            let right = list.drop_end(xs, mid)
            match binary_search(left, target) {
              some(i) => some(i + mid)
              none => binary_search(right, target)
            }
          }
      }
  }
```

**Diagnostic:**

```
error: pattern `none` cannot match List[Int] — the subject is not an Option
  --> /tmp/dojo-binary-search-2.almd:2:9
  in match pattern
  here: match xs {
  hint: the value is already a plain List[Int]. If it comes from an effect-fn call, its `!` already unwrapped it — use the value directly, or replace the `!` with `?? <default>` on that call for a fallback
  |
2 |   match xs {
  |         ^^
error: pattern `some(..)` cannot match List[Int] — the subject is not an Option
  --> /tmp/dojo-binary-search-2.almd:3:13
  in match pattern
  here: none => none
  hint: the value is already a plain List[Int]. If it comes from an effect-fn call, its `!` already unwrapped it — use the value directly, or replace the `!` with `?? <default>` on that call for a fallback
  |
3 |     none => none
  |             ^^^^
error[E001]: type mismatch in ?? fallback: expected Int but got Option[Int]
  --> /tmp/dojo-binary-search-2.almd:9:37
  in ?? fallback
  here: list.get(xs, 0) ?? some(0)
  hint: Fix the expression type or change the expected type
  |
9 |             list.get(xs, 0) ?? some(0)
  |                                     ^
error[E001]: type mismatch in if branches: expected Option[Int] but got Int — Option[Int] is the declared return type, and the branch at line 14 produces it
  --> /tmp/dojo-binary-search-2.almd:9:29
  in if branches
  here: list.get(xs, 0) ?? some(0)
  hint: The place holds an Option: write `some(...)` around the value, or `none` when there is none
  |
9 |             list.get(xs, 0) ?? some(0)
  |                             ^^

4 error(s) found
FAILED: /tmp/dojo-binary-search-2.almd
Compile error for /tmp/dojo-binary-search-2.almd:
compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 4 (FAIL)

```almide
fn binary_search(xs: List[Int], target: Int) -> Option[Int] = 
  if list.len(xs) == 0 then 
    none
  else {
    let mid = list.len(xs) / 2
    let left = list.drop(xs, mid)
    let right = list.drop_end(xs, mid)
    match list.binary_search(left, target) {
      some(i) => some(i + mid)
      none => 
        match list.binary_search(right, target) {
          some(i) => some(i + mid)
          none => none
        }
    }
  }
```

**Diagnostic:**

```
warning[E015]: fn 'binary_search' has the same signature as stdlib `list.binary_search`
  --> /tmp/dojo-binary-search-3.almd:1:1
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] =
  hint: Only the name and signature were compared; equivalent behaviour is not established. Review `list.binary_search` before deciding whether it implements your intended operation.
  |
1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] =
  | ^^
FAILED: /tmp/dojo-binary-search-3.almd
  test: binary_search first
  at:   /tmp/dojo-binary-search-3.almd:21
  expected: some(0)
  found:    some(2)

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
