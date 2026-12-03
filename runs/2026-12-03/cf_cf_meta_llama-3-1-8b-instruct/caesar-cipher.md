# caesar-cipher

- **model**: `cf:@cf/meta/llama-3.1-8b-instruct`
- **state**: `measured`
- **success**: no
- **retries**: 3
- **category**: type-error
- **diagnostic code**: `E005`

## Attempts

### Attempt 1 (FAIL)

```almide
fn encrypt(text: String, shift: Int) -> String = {
  let codepoints = string.to_list(text).map(string.to_codepoint)
  let shifted = codepoints.map(
    (codepoint) => {
      if (codepoint >= 97 && codepoint <= 122) {
        let base = codepoint - 97
        let shifted_base = (base + shift) % 26
        let shifted_codepoint = shifted_base + 97
        string.from_codepoint(shifted_codepoint) ?? ""
      } else {
        string.from_codepoint(codepoint) ?? ""
      }
    }
  )
  string.from_codepoints(shifted)
}

fn decrypt(text: String, shift: Int) -> String = {
  let codepoints = string.to_list(text).map(string.to_codepoint)
  let shifted = codepoints.map(
    (codepoint) => {
      if (codepoint >= 97 && codepoint <= 122) {
        let base = codepoint - 97
        let shifted_base = (base - shift + 26) % 26
        let shifted_codepoint = shifted_base + 97
        string.from_codepoint(shifted_codepoint) ?? ""
      } else {
        string.from_codepoint(codepoint) ?? ""
      }
    }
  )
  string.from_codepoints(shifted)
}
```

**Diagnostic:**

```
error: '&&' is not valid in Almide
  --> /tmp/dojo-caesar-cipher-0.almd:5:27
  in operator
  here: if (codepoint >= 97 && codepoint <= 122) {
  hint: Use 'and' for logical AND. Example: if a and b then ...
  try:
      a and b
  |
5 |       if (codepoint >= 97 && codepoint <= 122) {
  |                           ^^
error: if requires 'then', not a brace block
  --> /tmp/dojo-caesar-cipher-0.almd:5:48
  in if
  here: if (codepoint >= 97 && codepoint <= 122) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
  |
5 |       if (codepoint >= 97 && codepoint <= 122) {
  |                                                ^
error: '&&' is not valid in Almide
  --> /tmp/dojo-caesar-cipher-0.almd:22:27
  in operator
  here: if (codepoint >= 97 && codepoint <= 122) {
  hint: Use 'and' for logical AND. Example: if a and b then ...
  try:
      a and b
   |
22 |       if (codepoint >= 97 && codepoint <= 122) {
   |                           ^^
error: if requires 'then', not a brace block
  --> /tmp/dojo-caesar-cipher-0.almd:22:48
  in if
  here: if (codepoint >= 97 && codepoint <= 122) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
22 |       if (codepoint >= 97 && codepoint <= 122) {
   |                                                ^
error[E005]: argument 'f' expects fn(Option[Int]) -> B but got fn(Int) -> String
  --> /tmp/dojo-caesar-cipher-0.almd:3:17
  in call to list.map()
  here: let shifted = codepoints.map(
  hint: Fix the argument type
  |
3 |   let shifted = codepoints.map(
  |                 ^^^^^^^^^^
error[E002]: undefined function 'string.from_codepoints'
  --> /tmp/dojo-caesar-cipher-0.almd:15:3
  in call to string.from_codepoints()
  here: string.from_codepoints(shifted)
  hint: Did you mean `string.from_codepoint`?
  try:
      string.from_codepoint
   |
15 |   string.from_codepoints(shifted)
   |   ^^^^^^^^^^^^^^^^^^^^^^
error[E005]: argument 'f' expects fn(Option[Int]) -> B but got fn(Int) -> String
  --> /tmp/dojo-caesar-cipher-0.almd:20:17
  in call to list.map()
  here: let shifted = codepoints.map(
  hint: Fix the argument type
   |
20 |   let shifted = codepoints.map(
   |                 ^^^^^^^^^^
error[E002]: undefined function 'string.from_codepoints'
  --> /tmp/dojo-caesar-cipher-0.almd:32:3
  in call to string.from_codepoints()
  here: string.from_codepoints(shifted)
  hint: Did you mean `string.from_codepoint`?
  try:
      string.from_codepoint
   |
32 |   string.from_codepoints(shifted)
   |   ^^^^^^^^^^^^^^^^^^^^^^
error[E025]: cannot infer a concrete type for this expression (type List[?3])
  --> /tmp/dojo-caesar-cipher-0.almd:3:31
  in this expression with an unconstrained type
  here: let shifted = codepoints.map(
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: List[Int] = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
  |
3 |   let shifted = codepoints.map(
  |                               ^
error[E025]: cannot infer a concrete type for this expression (type List[?7])
  --> /tmp/dojo-caesar-cipher-0.almd:20:31
  in this expression with an unconstrained type
  here: let shifted = codepoints.map(
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: List[Int] = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
   |
20 |   let shifted = codepoints.map(
   |                               ^

10 error(s) found
FAILED: /tmp/dojo-caesar-cipher-0.almd
  parse error: '&&' is not valid in Almide
  parse error: if requires 'then', not a brace block
  parse error: '&&' is not valid in Almide
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-caesar-cipher-0.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (FAIL)

```almide
fn encrypt(text: String, shift: Int) -> String = {
  let codepoints = string.to_list(text).map(string.to_codepoint)
  let shifted = codepoints.map(
    (codepoint) => {
      if (codepoint >= 97 and codepoint <= 122) then {
        let base = codepoint - 97
        let shifted_base = (base + shift) % 26
        let shifted_codepoint = shifted_base + 97
        string.from_codepoint(shifted_codepoint) ?? ""
      } else {
        string.from_codepoint(codepoint) ?? ""
      }
    }
  )
  string.from_codepoints(shifted)
}

fn decrypt(text: String, shift: Int) -> String = {
  let codepoints = string.to_list(text).map(string.to_codepoint)
  let shifted = codepoints.map(
    (codepoint) => {
      if (codepoint >= 97 and codepoint <= 122) then {
        let base = codepoint - 97
        let shifted_base = (base - shift + 26) % 26
        let shifted_codepoint = shifted_base + 97
        string.from_codepoint(shifted_codepoint) ?? ""
      } else {
        string.from_codepoint(codepoint) ?? ""
      }
    }
  )
  string.from_codepoints(shifted)
}
```

**Diagnostic:**

```
error[E005]: argument 'f' expects fn(Option[Int]) -> B but got fn(Int) -> String
  --> /tmp/dojo-caesar-cipher-1.almd:3:17
  in call to list.map()
  here: let shifted = codepoints.map(
  hint: Fix the argument type
  |
3 |   let shifted = codepoints.map(
  |                 ^^^^^^^^^^
error[E002]: undefined function 'string.from_codepoints'
  --> /tmp/dojo-caesar-cipher-1.almd:15:3
  in call to string.from_codepoints()
  here: string.from_codepoints(shifted)
  hint: Did you mean `string.from_codepoint`?
  try:
      string.from_codepoint
   |
15 |   string.from_codepoints(shifted)
   |   ^^^^^^^^^^^^^^^^^^^^^^
error[E005]: argument 'f' expects fn(Option[Int]) -> B but got fn(Int) -> String
  --> /tmp/dojo-caesar-cipher-1.almd:20:17
  in call to list.map()
  here: let shifted = codepoints.map(
  hint: Fix the argument type
   |
20 |   let shifted = codepoints.map(
   |                 ^^^^^^^^^^
error[E002]: undefined function 'string.from_codepoints'
  --> /tmp/dojo-caesar-cipher-1.almd:32:3
  in call to string.from_codepoints()
  here: string.from_codepoints(shifted)
  hint: Did you mean `string.from_codepoint`?
  try:
      string.from_codepoint
   |
32 |   string.from_codepoints(shifted)
   |   ^^^^^^^^^^^^^^^^^^^^^^
error[E025]: cannot infer a concrete type for this expression (type List[?3])
  --> /tmp/dojo-caesar-cipher-1.almd:3:31
  in this expression with an unconstrained type
  here: let shifted = codepoints.map(
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: List[Int] = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
  |
3 |   let shifted = codepoints.map(
  |                               ^
error[E025]: cannot infer a concrete type for this expression (type List[?7])
  --> /tmp/dojo-caesar-cipher-1.almd:20:31
  in this expression with an unconstrained type
  here: let shifted = codepoints.map(
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: List[Int] = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
   |
20 |   let shifted = codepoints.map(
   |                               ^

6 error(s) found
FAILED: /tmp/dojo-caesar-cipher-1.almd
Compile error for /tmp/dojo-caesar-cipher-1.almd:
compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 3 (FAIL)

```almide
fn encrypt(text: String, shift: Int) -> String = {
  let codepoints = string.to_list(text).map(string.to_codepoint)
  let shifted = codepoints.map(
    (codepoint) => {
      if (codepoint >= 97 and codepoint <= 122) then {
        let base = codepoint - 97
        let shifted_base = (base + shift) % 26
        let shifted_codepoint = shifted_base + 97
        string.from_codepoint(shifted_codepoint) ?? ""
      } else {
        string.from_codepoint(codepoint) ?? ""
      }
    }
  )
  let result = string.from_codepoints(shifted)
  result
}

fn decrypt(text: String, shift: Int) -> String = {
  let codepoints = string.to_list(text).map(string.to_codepoint)
  let shifted = codepoints.map(
    (codepoint) => {
      if (codepoint >= 97 and codepoint <= 122) then {
        let base = codepoint - 97
        let shifted_base = (base - shift + 26) % 26
        let shifted_codepoint = shifted_base + 97
        string.from_codepoint(shifted_codepoint) ?? ""
      } else {
        string.from_codepoint(codepoint) ?? ""
      }
    }
  )
  let result = string.from_codepoints(shifted)
  result
}
```

**Diagnostic:**

```
error[E005]: argument 'f' expects fn(Option[Int]) -> B but got fn(Int) -> String
  --> /tmp/dojo-caesar-cipher-2.almd:3:17
  in call to list.map()
  here: let shifted = codepoints.map(
  hint: Fix the argument type
  |
3 |   let shifted = codepoints.map(
  |                 ^^^^^^^^^^
error[E002]: undefined function 'string.from_codepoints'
  --> /tmp/dojo-caesar-cipher-2.almd:15:16
  in call to string.from_codepoints()
  here: let result = string.from_codepoints(shifted)
  hint: Did you mean `string.from_codepoint`?
  try:
      string.from_codepoint
   |
15 |   let result = string.from_codepoints(shifted)
   |                ^^^^^^^^^^^^^^^^^^^^^^
error[E005]: argument 'f' expects fn(Option[Int]) -> B but got fn(Int) -> String
  --> /tmp/dojo-caesar-cipher-2.almd:21:17
  in call to list.map()
  here: let shifted = codepoints.map(
  hint: Fix the argument type
   |
21 |   let shifted = codepoints.map(
   |                 ^^^^^^^^^^
error[E002]: undefined function 'string.from_codepoints'
  --> /tmp/dojo-caesar-cipher-2.almd:33:16
  in call to string.from_codepoints()
  here: let result = string.from_codepoints(shifted)
  hint: Did you mean `string.from_codepoint`?
  try:
      string.from_codepoint
   |
33 |   let result = string.from_codepoints(shifted)
   |                ^^^^^^^^^^^^^^^^^^^^^^
error[E025]: cannot infer a concrete type for this expression (type List[?3])
  --> /tmp/dojo-caesar-cipher-2.almd:3:31
  in this expression with an unconstrained type
  here: let shifted = codepoints.map(
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: List[Int] = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
  |
3 |   let shifted = codepoints.map(
  |                               ^
error[E025]: cannot infer a concrete type for this expression (type List[?7])
  --> /tmp/dojo-caesar-cipher-2.almd:21:31
  in this expression with an unconstrained type
  here: let shifted = codepoints.map(
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: List[Int] = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
   |
21 |   let shifted = codepoints.map(
   |                               ^

6 error(s) found
FAILED: /tmp/dojo-caesar-cipher-2.almd
Compile error for /tmp/dojo-caesar-cipher-2.almd:
compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 4 (FAIL)

```almide
fn encrypt(text: String, shift: Int) -> String = {
  let codepoints = string.to_list(text).map(string.to_codepoint)
  let shifted = codepoints.map(
    (codepoint) => {
      if (codepoint >= 97 and codepoint <= 122) then {
        let base = codepoint - 97
        let shifted_base = (base + shift) % 26
        string.from_codepoint(shifted_base + 97) ?? ""
      } else {
        string.from_codepoint(codepoint) ?? ""
      }
    }
  )
  let result = string.from_codepoints(shifted)
  result
}

fn decrypt(text: String, shift: Int) -> String = {
  let codepoints = string.to_list(text).map(string.to_codepoint)
  let shifted = codepoints.map(
    (codepoint) => {
      if (codepoint >= 97 and codepoint <= 122) then {
        let base = codepoint - 97
        let shifted_base = (base - shift + 26) % 26
        string.from_codepoint(shifted_base + 97) ?? ""
      } else {
        string.from_codepoint(codepoint) ?? ""
      }
    }
  )
  let result = string.from_codepoints(shifted)
  result
}
```

**Diagnostic:**

```
error[E005]: argument 'f' expects fn(Option[Int]) -> B but got fn(Int) -> String
  --> /tmp/dojo-caesar-cipher-3.almd:3:17
  in call to list.map()
  here: let shifted = codepoints.map(
  hint: Fix the argument type
  |
3 |   let shifted = codepoints.map(
  |                 ^^^^^^^^^^
error[E002]: undefined function 'string.from_codepoints'
  --> /tmp/dojo-caesar-cipher-3.almd:14:16
  in call to string.from_codepoints()
  here: let result = string.from_codepoints(shifted)
  hint: Did you mean `string.from_codepoint`?
  try:
      string.from_codepoint
   |
14 |   let result = string.from_codepoints(shifted)
   |                ^^^^^^^^^^^^^^^^^^^^^^
error[E005]: argument 'f' expects fn(Option[Int]) -> B but got fn(Int) -> String
  --> /tmp/dojo-caesar-cipher-3.almd:20:17
  in call to list.map()
  here: let shifted = codepoints.map(
  hint: Fix the argument type
   |
20 |   let shifted = codepoints.map(
   |                 ^^^^^^^^^^
error[E002]: undefined function 'string.from_codepoints'
  --> /tmp/dojo-caesar-cipher-3.almd:31:16
  in call to string.from_codepoints()
  here: let result = string.from_codepoints(shifted)
  hint: Did you mean `string.from_codepoint`?
  try:
      string.from_codepoint
   |
31 |   let result = string.from_codepoints(shifted)
   |                ^^^^^^^^^^^^^^^^^^^^^^
error[E025]: cannot infer a concrete type for this expression (type List[?3])
  --> /tmp/dojo-caesar-cipher-3.almd:3:31
  in this expression with an unconstrained type
  here: let shifted = codepoints.map(
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: List[Int] = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
  |
3 |   let shifted = codepoints.map(
  |                               ^
error[E025]: cannot infer a concrete type for this expression (type List[?7])
  --> /tmp/dojo-caesar-cipher-3.almd:20:31
  in this expression with an unconstrained type
  here: let shifted = codepoints.map(
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: List[Int] = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
   |
20 |   let shifted = codepoints.map(
   |                               ^

6 error(s) found
FAILED: /tmp/dojo-caesar-cipher-3.almd
Compile error for /tmp/dojo-caesar-cipher-3.almd:
compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
