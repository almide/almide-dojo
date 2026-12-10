# is-palindrome

- **model**: `cf:@cf/meta/llama-3.1-8b-instruct`
- **state**: `measured`
- **success**: no
- **retries**: 3
- **category**: type-error
- **diagnostic code**: `E002`

## Attempts

### Attempt 1 (FAIL)

```almide
fn is_palindrome(s: String) -> Bool = 
  list.fold(s.to_list(), true, (acc, x) => 
    if acc then 
      match s.to_list().last() { 
        some(y) => x == y && list.drop(s.to_list(), 1).first() == s.to_list().first(), 
        none => true 
      } 
    else false 
  )
```

**Diagnostic:**

```
error: '&&' is not valid in Almide
  --> /tmp/dojo-is-palindrome-0.almd:5:27
  in operator
  here: some(y) => x == y && list.drop(s.to_list(), 1).first() == s.to_list().first(),
  hint: Use 'and' for logical AND. Example: if a and b then ...
  try:
      a and b
  |
5 |         some(y) => x == y && list.drop(s.to_list(), 1).first() == s.to_list().first(),
  |                           ^^

1 error(s) found
FAILED: /tmp/dojo-is-palindrome-0.almd
  parse error: '&&' is not valid in Almide
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-is-palindrome-0.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (FAIL)

```almide
fn is_palindrome(s: String) -> Bool = 
  list.fold(s.to_list(), true, (acc, x) => 
    if acc then 
      match s.to_list().last() { 
        some(y) => x == y and list.drop(s.to_list(), 1).first() == s.to_list().first(), 
        none => true 
      } 
    else false 
  )
```

**Diagnostic:**

```
FAILED: /tmp/dojo-is-palindrome-1.almd
  test: single char is palindrome
  at:   /tmp/dojo-is-palindrome-1.almd:12
  expected: true
  found:    false
  test: racecar is palindrome
  at:   /tmp/dojo-is-palindrome-1.almd:13
  expected: true
  found:    false
  test: abba is palindrome
  at:   /tmp/dojo-is-palindrome-1.almd:15
  expected: true
  found:    false
  test: a b a with spaces is palindrome
  at:   /tmp/dojo-is-palindrome-1.almd:17
  expected: true
  found:    false

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 3 (FAIL)

```almide
fn is_palindrome(s: String) -> Bool = 
  list.fold(s.to_list(), true, (acc, x) => 
    if acc then 
      match s.to_list().last() { 
        some(y) => x == y, 
        none => true 
      } 
    else false 
  )
```

**Diagnostic:**

```
FAILED: /tmp/dojo-is-palindrome-2.almd
  test: racecar is palindrome
  at:   /tmp/dojo-is-palindrome-2.almd:13
  expected: true
  found:    false
  test: abba is palindrome
  at:   /tmp/dojo-is-palindrome-2.almd:15
  expected: true
  found:    false
  test: a b a with spaces is palindrome
  at:   /tmp/dojo-is-palindrome-2.almd:17
  expected: true
  found:    false

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 4 (FAIL)

```almide
fn is_palindrome(s: String) -> Bool = 
  list.len(s.to_list()) <= 1 || 
  list.zip(s.to_list(), list.rev(s.to_list())).all((x, y) => x == y)
```

**Diagnostic:**

```
error: '||' is not valid in Almide
  --> /tmp/dojo-is-palindrome-3.almd:2:30
  in operator
  here: list.len(s.to_list()) <= 1 ||
  hint: Use 'or' for logical OR. Example: if a or b then ...
  try:
      a or b
  |
2 |   list.len(s.to_list()) <= 1 ||
  |                              ^^
error[E002]: undefined function 'list.rev'
  --> /tmp/dojo-is-palindrome-3.almd:3:25
  in call to list.rev()
  here: list.zip(s.to_list(), list.rev(s.to_list())).all((x, y) => x == y)
  hint: Did you mean `list.get`?
  try:
      list.get
  |
3 |   list.zip(s.to_list(), list.rev(s.to_list())).all((x, y) => x == y)
  |                         ^^^^^^^^
error[E005]: argument 'f' expects fn((String, ?4)) -> Bool but got fn(?2, ?2) -> Bool
  --> /tmp/dojo-is-palindrome-3.almd:3:34
  in call to list.all()
  here: list.zip(s.to_list(), list.rev(s.to_list())).all((x, y) => x == y)
  hint: Fix the argument type
  |
3 |   list.zip(s.to_list(), list.rev(s.to_list())).all((x, y) => x == y)
  |                                  ^
error[E025]: cannot infer a concrete type for this expression (type ?2)
  --> /tmp/dojo-is-palindrome-3.almd:3:62
  in this expression with an unconstrained type
  here: list.zip(s.to_list(), list.rev(s.to_list())).all((x, y) => x == y)
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: Int = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
  |
3 |   list.zip(s.to_list(), list.rev(s.to_list())).all((x, y) => x == y)
  |                                                              ^
error[E025]: cannot infer a concrete type for this expression (type List[(String, ?4)])
  --> /tmp/dojo-is-palindrome-3.almd:3:3
  in this expression with an unconstrained type
  here: list.zip(s.to_list(), list.rev(s.to_list())).all((x, y) => x == y)
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: List[(String, Int)] = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
  |
3 |   list.zip(s.to_list(), list.rev(s.to_list())).all((x, y) => x == y)
  |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

5 error(s) found
FAILED: /tmp/dojo-is-palindrome-3.almd
  parse error: '||' is not valid in Almide
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-is-palindrome-3.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
