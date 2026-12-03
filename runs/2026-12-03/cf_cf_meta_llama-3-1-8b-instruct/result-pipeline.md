# result-pipeline

- **model**: `cf:@cf/meta/llama-3.1-8b-instruct`
- **state**: `measured`
- **success**: no
- **retries**: 3
- **category**: parse-error

## Attempts

### Attempt 1 (FAIL)

```almide
fn parse_int(s: String) -> Result[Int, String] = 
  match int.parse(s) {
    ok(n) => ok(n)
    err(e) => err(e)
  }

fn validate_positive(n: Int) -> Result[Int, String] = 
  if n > 0 then ok(n) else err("must be positive: " + int.to_string(n))

fn validate_range(n: Int, lo: Int, hi: Int) -> Result[Int, String] = 
  if lo <= n && n <= hi then ok(n) else err("out of range: " + int.to_string(n))

fn process(input: String) -> Result[String, String] = 
  parse_int(input)
  |> result.flat_map(fn(x) => validate_positive(x))
  |> result.flat_map(fn(x) => validate_range(x, 1, 100))
  |> result.map(fn(x) => "valid: " + int.to_string(x))
```

**Diagnostic:**

```
error: '&&' is not valid in Almide
  --> /tmp/dojo-result-pipeline-0.almd:11:14
  in operator
  here: if lo <= n && n <= hi then ok(n) else err("out of range: " + int.to_string(n))
  hint: Use 'and' for logical AND. Example: if a and b then ...
  try:
      a and b
   |
11 |   if lo <= n && n <= hi then ok(n) else err("out of range: " + int.to_string(n))
   |              ^^
error: Expected expression at line 15:22 (got Fn 'fn')
  --> /tmp/dojo-result-pipeline-0.almd:15:22
  here: |> result.flat_map(fn(x) => validate_positive(x))
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
15 |   |> result.flat_map(fn(x) => validate_positive(x))
   |                      ^
error: Expected function name at line 15:24 (got LParen '(')
  --> /tmp/dojo-result-pipeline-0.almd:15:24
  here: |> result.flat_map(fn(x) => validate_positive(x))
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
15 |   |> result.flat_map(fn(x) => validate_positive(x))
   |                        ^
error: Expected function name at line 16:24 (got LParen '(')
  --> /tmp/dojo-result-pipeline-0.almd:16:24
  here: |> result.flat_map(fn(x) => validate_range(x, 1, 100))
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
16 |   |> result.flat_map(fn(x) => validate_range(x, 1, 100))
   |                        ^
error: Expected function name at line 17:19 (got LParen '(')
  --> /tmp/dojo-result-pipeline-0.almd:17:19
  here: |> result.map(fn(x) => "valid: " + int.to_string(x))
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
17 |   |> result.map(fn(x) => "valid: " + int.to_string(x))
   |                   ^

5 error(s) found
FAILED: /tmp/dojo-result-pipeline-0.almd
  parse error: '&&' is not valid in Almide
  parse error: Expected expression at line 15:22 (got Fn 'fn')
  parse error: Expected function name at line 15:24 (got LParen '(')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-result-pipeline-0.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (FAIL)

```almide
fn parse_int(s: String) -> Result[Int, String] = 
  match int.parse(s) {
    ok(n) => ok(n)
    err(e) => err(e)
  }

fn validate_positive(n: Int) -> Result[Int, String] = 
  if n > 0 then ok(n) else err("must be positive: " + int.to_string(n))

fn validate_range(n: Int, lo: Int, hi: Int) -> Result[Int, String] = 
  if lo <= n and n <= hi then ok(n) else err("out of range: " + int.to_string(n))

fn process(input: String) -> Result[String, String] = 
  parse_int(input)
  |> result.flat_map(fn(x) => validate_positive(x))
  |> result.flat_map(fn(x) => validate_range(x, 1, 100))
  |> result.map(fn(x) => "valid: " + int.to_string(x))
```

**Diagnostic:**

```
error: Expected expression at line 15:22 (got Fn 'fn')
  --> /tmp/dojo-result-pipeline-1.almd:15:22
  here: |> result.flat_map(fn(x) => validate_positive(x))
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
15 |   |> result.flat_map(fn(x) => validate_positive(x))
   |                      ^
error: Expected function name at line 15:24 (got LParen '(')
  --> /tmp/dojo-result-pipeline-1.almd:15:24
  here: |> result.flat_map(fn(x) => validate_positive(x))
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
15 |   |> result.flat_map(fn(x) => validate_positive(x))
   |                        ^
error: Expected function name at line 16:24 (got LParen '(')
  --> /tmp/dojo-result-pipeline-1.almd:16:24
  here: |> result.flat_map(fn(x) => validate_range(x, 1, 100))
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
16 |   |> result.flat_map(fn(x) => validate_range(x, 1, 100))
   |                        ^
error: Expected function name at line 17:19 (got LParen '(')
  --> /tmp/dojo-result-pipeline-1.almd:17:19
  here: |> result.map(fn(x) => "valid: " + int.to_string(x))
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
17 |   |> result.map(fn(x) => "valid: " + int.to_string(x))
   |                   ^

4 error(s) found
FAILED: /tmp/dojo-result-pipeline-1.almd
  parse error: Expected expression at line 15:22 (got Fn 'fn')
  parse error: Expected function name at line 15:24 (got LParen '(')
  parse error: Expected function name at line 16:24 (got LParen '(')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-result-pipeline-1.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 3 (FAIL)

```almide
fn parse_int(s: String) -> Result[Int, String] = 
  match int.parse(s) {
    ok(n) => ok(n)
    err(e) => err(e)
  }

fn validate_positive(n: Int) -> Result[Int, String] = 
  if n > 0 then ok(n) else err("must be positive: " + int.to_string(n))

fn validate_range(n: Int, lo: Int, hi: Int) -> Result[Int, String] = 
  if lo <= n and n <= hi then ok(n) else err("out of range: " + int.to_string(n))

fn process(input: String) -> Result[String, String] = 
  parse_int(input)
  |> result.flat_map(fn(x) => validate_positive(x))
  |> result.flat_map(fn(x) => validate_range(x, 1, 100))
  |> result.map(fn(x) => "valid: " + int.to_string(x))

fn process(input: String) -> Result[String, String] = 
  parse_int(input)
  -> result.flat_map(validate_positive)
  -> result.flat_map(fn(x) => validate_range(x, 1, 100))
  -> result.map(fn(x) => "valid: " + int.to_string(x))
```

**Diagnostic:**

```
error: Expected expression at line 15:22 (got Fn 'fn')
  --> /tmp/dojo-result-pipeline-2.almd:15:22
  here: |> result.flat_map(fn(x) => validate_positive(x))
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
15 |   |> result.flat_map(fn(x) => validate_positive(x))
   |                      ^
error: Expected function name at line 15:24 (got LParen '(')
  --> /tmp/dojo-result-pipeline-2.almd:15:24
  here: |> result.flat_map(fn(x) => validate_positive(x))
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
15 |   |> result.flat_map(fn(x) => validate_positive(x))
   |                        ^
error: Expected function name at line 16:24 (got LParen '(')
  --> /tmp/dojo-result-pipeline-2.almd:16:24
  here: |> result.flat_map(fn(x) => validate_range(x, 1, 100))
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
16 |   |> result.flat_map(fn(x) => validate_range(x, 1, 100))
   |                        ^
error: Expected function name at line 17:19 (got LParen '(')
  --> /tmp/dojo-result-pipeline-2.almd:17:19
  here: |> result.map(fn(x) => "valid: " + int.to_string(x))
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
17 |   |> result.map(fn(x) => "valid: " + int.to_string(x))
   |                   ^
error: this indented line is not part of `fn process`: a body without braces is a single expression
  --> /tmp/dojo-result-pipeline-2.almd:21:3
  in fn body
  here: -> result.flat_map(validate_positive)
  hint: `fn process` ends after its first expression (line 20), so line 21 is read as a new top-level declaration. To run several statements, wrap the body in braces:
  try:
      fn process(input: String) -> Result[String, String] = {
        parse_int(input)
        -> result.flat_map(validate_positive)
        -> result.flat_map(fn(x) => validate_range(x, 1, 100))
        -> result.map(fn(x) => "valid: " + int.to_string(x))
      }
   |
19 | fn process(input: String) -> Result[String, String] =
   | ------------- declared here
...
21 |   -> result.flat_map(validate_positive)
   |   ^^
error: Expected function name at line 22:24 (got LParen '(')
  --> /tmp/dojo-result-pipeline-2.almd:22:24
  here: -> result.flat_map(fn(x) => validate_range(x, 1, 100))
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
22 |   -> result.flat_map(fn(x) => validate_range(x, 1, 100))
   |                        ^
error: Expected function name at line 23:19 (got LParen '(')
  --> /tmp/dojo-result-pipeline-2.almd:23:19
  here: -> result.map(fn(x) => "valid: " + int.to_string(x))
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
23 |   -> result.map(fn(x) => "valid: " + int.to_string(x))
   |                   ^
error[E012]: duplicate function 'process'
  at line 19
  in fn process
  here: fn process(input: String) -> Result[String, String] =
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
   |
13 | fn process(input: String) -> Result[String, String] =
   | ---------------------------------- first definition of 'process' here
...
19 | fn process(input: String) -> Result[String, String] =
   | ^
error[E001]: type mismatch in fn 'process': expected Result[String, String] but got Result[Int, String]
  --> /tmp/dojo-result-pipeline-2.almd:20:3
  in fn 'process'
  here: parse_int(input)
  hint: Fix the expression type or change the expected type
   |
20 |   parse_int(input)
   |   ^^^^^^^^^^^^^^^^

9 error(s) found
FAILED: /tmp/dojo-result-pipeline-2.almd
  parse error: Expected expression at line 15:22 (got Fn 'fn')
  parse error: Expected function name at line 15:24 (got LParen '(')
  parse error: Expected function name at line 16:24 (got LParen '(')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-result-pipeline-2.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 4 (FAIL)

```almide
fn parse_int(s: String) -> Result[Int, String] = 
  match int.parse(s) {
    ok(n) => ok(n)
    err(e) => err(e)
  }

fn validate_positive(n: Int) -> Result[Int, String] = 
  if n > 0 then ok(n) else err("must be positive: " + int.to_string(n))

fn validate_range(n: Int, lo: Int, hi: Int) -> Result[Int, String] = 
  if lo <= n and n <= hi then ok(n) else err("out of range: " + int.to_string(n))

fn process(input: String) -> Result[String, String] = {
  parse_int(input)
  -> result.flat_map(validate_positive)
  -> result.flat_map(fn(x) => validate_range(x, 1, 100))
  -> result.map(fn(x) => "valid: " + int.to_string(x))
}
```

**Diagnostic:**

```
error: Expected expression at line 15:3 (got Arrow '->')
  --> /tmp/dojo-result-pipeline-3.almd:15:3
  here: -> result.flat_map(validate_positive)
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
15 |   -> result.flat_map(validate_positive)
   |   ^
error[E001]: type mismatch in fn 'process': expected Result[String, String] but got Unit
  --> /tmp/dojo-result-pipeline-3.almd:14:13
  in fn 'process'
  here: parse_int(input)
  hint: Fix the expression type or change the expected type
  try:
      // fn body ends with a statement (returns Unit); add a final expression that evaluates to Result[String, String]:
      //   let tmp = <computation>
      //   tmp                            // <-- the returned value
      // Or inline:
      //   <expression>                   // must have type Result[String, String]
   |
14 |   parse_int(input)
   |             ^^^^^
error[E042]: this statement discards a Result — the error would be silently dropped
  --> /tmp/dojo-result-pipeline-3.almd:14:3
  in unused Result
  here: parse_int(input)
  hint: Propagate it with `expr!`, or discard it on purpose with `let _ = expr` (the explicit-discard spelling, ADR-0008 D2). Matching on ok/err also consumes it.
   |
14 |   parse_int(input)
   |   ^^^^^^^^^^^^^^^^

3 error(s) found
FAILED: /tmp/dojo-result-pipeline-3.almd
  parse error: Expected expression at line 15:3 (got Arrow '->')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-result-pipeline-3.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
