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
  let shifted = codepoints.map { codepoint ->
    if codepoint >= 97 && codepoint <= 122 then
      ((codepoint - 97 + shift) % 26 + 97).to_string()
    else
      codepoint.to_string()
  }
  string.from_codepoint(shifted).?? ""
}

fn decrypt(text: String, shift: Int) -> String = {
  let codepoints = string.to_list(text).map(string.to_codepoint)
  let shifted = codepoints.map { codepoint ->
    if codepoint >= 97 && codepoint <= 122 then
      ((codepoint - 97 - shift + 26) % 26 + 97).to_string()
    else
      codepoint.to_string()
  }
  string.from_codepoint(shifted).?? ""
}
```

**Diagnostic:**

```
error: Expected expression at line 3:44 (got Arrow '->')
  --> /tmp/dojo-caesar-cipher-0.almd:3:44
  here: let shifted = codepoints.map { codepoint ->
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
  |
3 |   let shifted = codepoints.map { codepoint ->
  |                                            ^
error: '&&' is not valid in Almide
  --> /tmp/dojo-caesar-cipher-0.almd:4:24
  in operator
  here: if codepoint >= 97 && codepoint <= 122 then
  hint: Use 'and' for logical AND. Example: if a and b then ...
  try:
      a and b
  |
4 |     if codepoint >= 97 && codepoint <= 122 then
  |                        ^^
error: Expected name at line 9:34 (got QuestionQuestion '??')
  --> /tmp/dojo-caesar-cipher-0.almd:9:34
  here: string.from_codepoint(shifted).?? ""
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
  |
9 |   string.from_codepoint(shifted).?? ""
  |                                  ^
error: Expected expression at line 14:44 (got Arrow '->')
  --> /tmp/dojo-caesar-cipher-0.almd:14:44
  here: let shifted = codepoints.map { codepoint ->
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
14 |   let shifted = codepoints.map { codepoint ->
   |                                            ^
error: '&&' is not valid in Almide
  --> /tmp/dojo-caesar-cipher-0.almd:15:24
  in operator
  here: if codepoint >= 97 && codepoint <= 122 then
  hint: Use 'and' for logical AND. Example: if a and b then ...
  try:
      a and b
   |
15 |     if codepoint >= 97 && codepoint <= 122 then
   |                        ^^
error: Expected name at line 20:34 (got QuestionQuestion '??')
  --> /tmp/dojo-caesar-cipher-0.almd:20:34
  here: string.from_codepoint(shifted).?? ""
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
20 |   string.from_codepoint(shifted).?? ""
   |                                  ^
error[E013]: no field 'map' on list
  --> /tmp/dojo-caesar-cipher-0.almd:3:17
  in field access .map
  here: let shifted = codepoints.map { codepoint ->
  hint: Almide values have no fields. Use `list.<fn>(x)` (or `x |> list.<fn>`) — see docs/stdlib/list.md for available functions.
  |
3 |   let shifted = codepoints.map { codepoint ->
  |                 ^^^^^^^^^^
error[E003]: undefined variable 'codepoint'
  --> /tmp/dojo-caesar-cipher-0.almd:3:34
  in variable codepoint
  here: let shifted = codepoints.map { codepoint ->
  hint: Did you mean `codepoints`?
  try:
      codepoints
  |
3 |   let shifted = codepoints.map { codepoint ->
  |                                  ^^^^^^^^^
error[E003]: undefined variable 'codepoint'
  --> /tmp/dojo-caesar-cipher-0.almd:4:8
  in variable codepoint
  here: if codepoint >= 97 && codepoint <= 122 then
  hint: Did you mean `codepoints`?
  try:
      codepoints
  |
4 |     if codepoint >= 97 && codepoint <= 122 then
  |        ^^^^^^^^^
error[E003]: undefined variable 'codepoint'
  --> /tmp/dojo-caesar-cipher-0.almd:4:27
  in variable codepoint
  here: if codepoint >= 97 && codepoint <= 122 then
  hint: Did you mean `codepoints`?
  try:
      codepoints
  |
4 |     if codepoint >= 97 && codepoint <= 122 then
  |                           ^^^^^^^^^
error[E003]: undefined variable 'codepoint'
  --> /tmp/dojo-caesar-cipher-0.almd:5:9
  in variable codepoint
  here: ((codepoint - 97 + shift) % 26 + 97).to_string()
  hint: Did you mean `codepoints`?
  try:
      codepoints
  |
5 |       ((codepoint - 97 + shift) % 26 + 97).to_string()
  |         ^^^^^^^^^
error[E003]: undefined variable 'codepoint'
  --> /tmp/dojo-caesar-cipher-0.almd:7:7
  in variable codepoint
  here: codepoint.to_string()
  hint: Did you mean `codepoints`?
  try:
      codepoints
  |
7 |       codepoint.to_string()
  |       ^^^^^^^^^
error[E013]: no field 'map' on list
  --> /tmp/dojo-caesar-cipher-0.almd:14:17
  in field access .map
  here: let shifted = codepoints.map { codepoint ->
  hint: Almide values have no fields. Use `list.<fn>(x)` (or `x |> list.<fn>`) — see docs/stdlib/list.md for available functions.
   |
14 |   let shifted = codepoints.map { codepoint ->
   |                 ^^^^^^^^^^
error[E003]: undefined variable 'codepoint'
  --> /tmp/dojo-caesar-cipher-0.almd:14:34
  in variable codepoint
  here: let shifted = codepoints.map { codepoint ->
  hint: Did you mean `codepoints`?
  try:
      codepoints
   |
14 |   let shifted = codepoints.map { codepoint ->
   |                                  ^^^^^^^^^
error[E003]: undefined variable 'codepoint'
  --> /tmp/dojo-caesar-cipher-0.almd:15:8
  in variable codepoint
  here: if codepoint >= 97 && codepoint <= 122 then
  hint: Did you mean `codepoints`?
  try:
      codepoints
   |
15 |     if codepoint >= 97 && codepoint <= 122 then
   |        ^^^^^^^^^
error[E003]: undefined variable 'codepoint'
  --> /tmp/dojo-caesar-cipher-0.almd:15:27
  in variable codepoint
  here: if codepoint >= 97 && codepoint <= 122 then
  hint: Did you mean `codepoints`?
  try:
      codepoints
   |
15 |     if codepoint >= 97 && codepoint <= 122 then
   |                           ^^^^^^^^^
error[E003]: undefined variable 'codepoint'
  --> /tmp/dojo-caesar-cipher-0.almd:16:9
  in variable codepoint
  here: ((codepoint - 97 - shift + 26) % 26 + 97).to_string()
  hint: Did you mean `codepoints`?
  try:
      codepoints
   |
16 |       ((codepoint - 97 - shift + 26) % 26 + 97).to_string()
   |         ^^^^^^^^^
error[E003]: undefined variable 'codepoint'
  --> /tmp/dojo-caesar-cipher-0.almd:18:7
  in variable codepoint
  here: codepoint.to_string()
  hint: Did you mean `codepoints`?
  try:
      codepoints
   |
18 |       codepoint.to_string()
   |       ^^^^^^^^^
error[E001]: type mismatch in fn 'encrypt': expected String but got Unit
  --> /tmp/dojo-caesar-cipher-0.almd:7:7
  in fn 'encrypt'
  here: codepoint.to_string()
  hint: Fix the expression type or change the expected type
  try:
      // fn body ends with a statement (returns Unit); add a final expression that evaluates to String:
      //   let tmp = <computation>
      //   tmp                            // <-- the returned value
      // Or inline:
      //   <expression>                   // must have type String
  |
7 |       codepoint.to_string()
  |       ^^^^^^^^^
error[E001]: type mismatch in fn 'decrypt': expected String but got Unit
  --> /tmp/dojo-caesar-cipher-0.almd:18:7
  in fn 'decrypt'
  here: codepoint.to_string()
  hint: Fix the expression type or change the expected type
  try:
      // fn body ends with a statement (returns Unit); add a final expression that evaluates to String:
      //   let tmp = <computation>
      //   tmp                            // <-- the returned value
      // Or inline:
      //   <expression>                   // must have type String
   |
18 |       codepoint.to_string()
   |       ^^^^^^^^^
error[E025]: cannot infer a concrete type for this expression (type ?0)
  --> /tmp/dojo-caesar-cipher-0.almd:5:7
  in this expression with an unconstrained type
  here: ((codepoint - 97 + shift) % 26 + 97).to_string()
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: Int = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
  |
5 |       ((codepoint - 97 + shift) % 26 + 97).to_string()
  |       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E025]: cannot infer a concrete type for this expression (type ?0)
  --> /tmp/dojo-caesar-cipher-0.almd:7:7
  in this expression with an unconstrained type
  here: codepoint.to_string()
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: Int = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
  |
7 |       codepoint.to_string()
  |       ^^^^^^^^^^^^^^^^^^^^^
error[E025]: cannot infer a concrete type for this expression (type ?0)
  --> /tmp/dojo-caesar-cipher-0.almd:3:32
  in this expression with an unconstrained type
  here: let shifted = codepoints.map { codepoint ->
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: Int = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
  |
3 |   let shifted = codepoints.map { codepoint ->
  |                                ^
error[E025]: cannot infer a concrete type for this expression (type ?2)
  --> /tmp/dojo-caesar-cipher-0.almd:16:7
  in this expression with an unconstrained type
  here: ((codepoint - 97 - shift + 26) % 26 + 97).to_string()
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: Int = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
   |
16 |       ((codepoint - 97 - shift + 26) % 26 + 97).to_string()
   |       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E025]: cannot infer a concrete type for this expression (type ?2)
  --> /tmp/dojo-caesar-cipher-0.almd:18:7
  in this expression with an unconstrained type
  here: codepoint.to_string()
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: Int = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
   |
18 |       codepoint.to_string()
   |       ^^^^^^^^^^^^^^^^^^^^^
error[E025]: cannot infer a concrete type for this expression (type ?2)
  --> /tmp/dojo-caesar-cipher-0.almd:14:32
  in this expression with an unconstrained type
  here: let shifted = codepoints.map { codepoint ->
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: Int = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
   |
14 |   let shifted = codepoints.map { codepoint ->
   |                                ^

26 error(s) found
FAILED: /tmp/dojo-caesar-cipher-0.almd
  parse error: Expected expression at line 3:44 (got Arrow '->')
  parse error: '&&' is not valid in Almide
  parse error: Expected name at line 9:34 (got QuestionQuestion '??')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-caesar-cipher-0.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (FAIL)

```almide
fn encrypt(text: String, shift: Int) -> String = {
  let codepoints = string.to_list(text).map(string.to_codepoint)
  let shifted = codepoints.map((codepoint) => {
    if codepoint >= 97 && codepoint <= 122 then
      ((codepoint - 97 + shift) % 26 + 97).to_string()
    else
      codepoint.to_string()
  })
  string.from_codepoint(shifted).?? ""
}

fn decrypt(text: String, shift: Int) -> String = {
  let codepoints = string.to_list(text).map(string.to_codepoint)
  let shifted = codepoints.map((codepoint) => {
    if codepoint >= 97 && codepoint <= 122 then
      ((codepoint - 97 - shift + 26) % 26 + 97).to_string()
    else
      codepoint.to_string()
  })
  string.from_codepoint(shifted).?? ""
}
```

**Diagnostic:**

```
error: '&&' is not valid in Almide
  --> /tmp/dojo-caesar-cipher-1.almd:4:24
  in operator
  here: if codepoint >= 97 && codepoint <= 122 then
  hint: Use 'and' for logical AND. Example: if a and b then ...
  try:
      a and b
  |
4 |     if codepoint >= 97 && codepoint <= 122 then
  |                        ^^
error: Expected name at line 9:34 (got QuestionQuestion '??')
  --> /tmp/dojo-caesar-cipher-1.almd:9:34
  here: string.from_codepoint(shifted).?? ""
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
  |
9 |   string.from_codepoint(shifted).?? ""
  |                                  ^
error: '&&' is not valid in Almide
  --> /tmp/dojo-caesar-cipher-1.almd:15:24
  in operator
  here: if codepoint >= 97 && codepoint <= 122 then
  hint: Use 'and' for logical AND. Example: if a and b then ...
  try:
      a and b
   |
15 |     if codepoint >= 97 && codepoint <= 122 then
   |                        ^^
error: Expected name at line 20:34 (got QuestionQuestion '??')
  --> /tmp/dojo-caesar-cipher-1.almd:20:34
  here: string.from_codepoint(shifted).?? ""
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
20 |   string.from_codepoint(shifted).?? ""
   |                                  ^
error[E005]: argument 'f' expects fn(Option[Int]) -> B but got fn(Int) -> String
  --> /tmp/dojo-caesar-cipher-1.almd:3:17
  in call to list.map()
  here: let shifted = codepoints.map((codepoint) => {
  hint: Fix the argument type
  |
3 |   let shifted = codepoints.map((codepoint) => {
  |                 ^^^^^^^^^^
error[E005]: argument 'f' expects fn(Option[Int]) -> B but got fn(Int) -> String
  --> /tmp/dojo-caesar-cipher-1.almd:14:17
  in call to list.map()
  here: let shifted = codepoints.map((codepoint) => {
  hint: Fix the argument type
   |
14 |   let shifted = codepoints.map((codepoint) => {
   |                 ^^^^^^^^^^
error[E001]: type mismatch in fn 'encrypt': expected String but got Unit
  --> /tmp/dojo-caesar-cipher-1.almd:3:17
  in fn 'encrypt'
  here: let shifted = codepoints.map((codepoint) => {
  hint: Fix the expression type or change the expected type
  try:
      // fn body ends with a statement (returns Unit); add a final expression that evaluates to String:
      //   let tmp = <computation>
      //   tmp                            // <-- the returned value
      // Or inline:
      //   <expression>                   // must have type String
  |
3 |   let shifted = codepoints.map((codepoint) => {
  |                 ^^^^^^^^^^
error[E001]: type mismatch in fn 'decrypt': expected String but got Unit
  --> /tmp/dojo-caesar-cipher-1.almd:14:17
  in fn 'decrypt'
  here: let shifted = codepoints.map((codepoint) => {
  hint: Fix the expression type or change the expected type
  try:
      // fn body ends with a statement (returns Unit); add a final expression that evaluates to String:
      //   let tmp = <computation>
      //   tmp                            // <-- the returned value
      // Or inline:
      //   <expression>                   // must have type String
   |
14 |   let shifted = codepoints.map((codepoint) => {
   |                 ^^^^^^^^^^
error[E025]: cannot infer a concrete type for this expression (type List[?3])
  --> /tmp/dojo-caesar-cipher-1.almd:3:31
  in this expression with an unconstrained type
  here: let shifted = codepoints.map((codepoint) => {
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: List[Int] = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
  |
3 |   let shifted = codepoints.map((codepoint) => {
  |                               ^
error[E025]: cannot infer a concrete type for this expression (type List[?7])
  --> /tmp/dojo-caesar-cipher-1.almd:14:31
  in this expression with an unconstrained type
  here: let shifted = codepoints.map((codepoint) => {
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: List[Int] = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
   |
14 |   let shifted = codepoints.map((codepoint) => {
   |                               ^

10 error(s) found
FAILED: /tmp/dojo-caesar-cipher-1.almd
  parse error: '&&' is not valid in Almide
  parse error: Expected name at line 9:34 (got QuestionQuestion '??')
  parse error: '&&' is not valid in Almide
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-caesar-cipher-1.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 3 (FAIL)

```almide
fn encrypt(text: String, shift: Int) -> String = {
  let codepoints = string.to_list(text).map(string.to_codepoint)
  let shifted = codepoints.map((codepoint) => {
    if codepoint >= 97 and codepoint <= 122 then
      ((codepoint - 97 + shift) % 26 + 97).to_string()
    else
      codepoint.to_string()
  })
  string.from_codepoint(shifted).unwrap_or("")
}

fn decrypt(text: String, shift: Int) -> String = {
  let codepoints = string.to_list(text).map(string.to_codepoint)
  let shifted = codepoints.map((codepoint) => {
    if codepoint >= 97 and codepoint <= 122 then
      ((codepoint - 97 - shift + 26) % 26 + 97).to_string()
    else
      codepoint.to_string()
  })
  string.from_codepoint(shifted).unwrap_or("")
}
```

**Diagnostic:**

```
error[E005]: argument 'f' expects fn(Option[Int]) -> B but got fn(Int) -> String
  --> /tmp/dojo-caesar-cipher-2.almd:3:17
  in call to list.map()
  here: let shifted = codepoints.map((codepoint) => {
  hint: Fix the argument type
  |
3 |   let shifted = codepoints.map((codepoint) => {
  |                 ^^^^^^^^^^
error[E005]: argument 'n' expects Int but got List[?3]
  --> /tmp/dojo-caesar-cipher-2.almd:9:25
  in call to string.from_codepoint()
  here: string.from_codepoint(shifted).unwrap_or("")
  hint: Fix the argument type
  |
9 |   string.from_codepoint(shifted).unwrap_or("")
  |                         ^^^^^^^
error[E005]: argument 'f' expects fn(Option[Int]) -> B but got fn(Int) -> String
  --> /tmp/dojo-caesar-cipher-2.almd:14:17
  in call to list.map()
  here: let shifted = codepoints.map((codepoint) => {
  hint: Fix the argument type
   |
14 |   let shifted = codepoints.map((codepoint) => {
   |                 ^^^^^^^^^^
error[E005]: argument 'n' expects Int but got List[?7]
  --> /tmp/dojo-caesar-cipher-2.almd:20:25
  in call to string.from_codepoint()
  here: string.from_codepoint(shifted).unwrap_or("")
  hint: Fix the argument type
   |
20 |   string.from_codepoint(shifted).unwrap_or("")
   |                         ^^^^^^^
error[E025]: cannot infer a concrete type for this expression (type List[?3])
  --> /tmp/dojo-caesar-cipher-2.almd:3:31
  in this expression with an unconstrained type
  here: let shifted = codepoints.map((codepoint) => {
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: List[Int] = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
  |
3 |   let shifted = codepoints.map((codepoint) => {
  |                               ^
error[E025]: cannot infer a concrete type for this expression (type List[?7])
  --> /tmp/dojo-caesar-cipher-2.almd:14:31
  in this expression with an unconstrained type
  here: let shifted = codepoints.map((codepoint) => {
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: List[Int] = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
   |
14 |   let shifted = codepoints.map((codepoint) => {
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
  let shifted = codepoints.map((codepoint) => {
    if codepoint >= 97 and codepoint <= 122 then
      ((codepoint - 97 + shift) % 26 + 97).to_string()
    else
      codepoint.to_string()
  })
  let result = string.from_codepoint(shifted).unwrap_or("")
  result
}

fn decrypt(text: String, shift: Int) -> String = {
  let codepoints = string.to_list(text).map(string.to_codepoint)
  let shifted = codepoints.map((codepoint) => {
    if codepoint >= 97 and codepoint <= 122 then
      ((codepoint - 97 - shift + 26) % 26 + 97).to_string()
    else
      codepoint.to_string()
  })
  let result = string.from_codepoint(shifted).unwrap_or("")
  result
}
```

**Diagnostic:**

```
error[E005]: argument 'f' expects fn(Option[Int]) -> B but got fn(Int) -> String
  --> /tmp/dojo-caesar-cipher-3.almd:3:17
  in call to list.map()
  here: let shifted = codepoints.map((codepoint) => {
  hint: Fix the argument type
  |
3 |   let shifted = codepoints.map((codepoint) => {
  |                 ^^^^^^^^^^
error[E005]: argument 'n' expects Int but got List[?3]
  --> /tmp/dojo-caesar-cipher-3.almd:9:38
  in call to string.from_codepoint()
  here: let result = string.from_codepoint(shifted).unwrap_or("")
  hint: Fix the argument type
  |
9 |   let result = string.from_codepoint(shifted).unwrap_or("")
  |                                      ^^^^^^^
error[E005]: argument 'f' expects fn(Option[Int]) -> B but got fn(Int) -> String
  --> /tmp/dojo-caesar-cipher-3.almd:15:17
  in call to list.map()
  here: let shifted = codepoints.map((codepoint) => {
  hint: Fix the argument type
   |
15 |   let shifted = codepoints.map((codepoint) => {
   |                 ^^^^^^^^^^
error[E005]: argument 'n' expects Int but got List[?7]
  --> /tmp/dojo-caesar-cipher-3.almd:21:38
  in call to string.from_codepoint()
  here: let result = string.from_codepoint(shifted).unwrap_or("")
  hint: Fix the argument type
   |
21 |   let result = string.from_codepoint(shifted).unwrap_or("")
   |                                      ^^^^^^^
error[E025]: cannot infer a concrete type for this expression (type List[?3])
  --> /tmp/dojo-caesar-cipher-3.almd:3:31
  in this expression with an unconstrained type
  here: let shifted = codepoints.map((codepoint) => {
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: List[Int] = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
  |
3 |   let shifted = codepoints.map((codepoint) => {
  |                               ^
error[E025]: cannot infer a concrete type for this expression (type List[?7])
  --> /tmp/dojo-caesar-cipher-3.almd:15:31
  in this expression with an unconstrained type
  here: let shifted = codepoints.map((codepoint) => {
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: List[Int] = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
   |
15 |   let shifted = codepoints.map((codepoint) => {
   |                               ^

6 error(s) found
FAILED: /tmp/dojo-caesar-cipher-3.almd
Compile error for /tmp/dojo-caesar-cipher-3.almd:
compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
