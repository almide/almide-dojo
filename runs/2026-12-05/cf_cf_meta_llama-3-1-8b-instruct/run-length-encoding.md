# run-length-encoding

- **model**: `cf:@cf/meta/llama-3.1-8b-instruct`
- **state**: `measured`
- **success**: no
- **retries**: 3
- **category**: parse-error

## Attempts

### Attempt 1 (FAIL)

```almide
fn rle_encode(s: String) -> String {
  let xs = string.to_list(s);
  let mut result = "";
  let mut count = 0;
  let mut prev = none;
  for x in xs {
    if prev == some(x) {
      count += 1;
    } else {
      if prev != none {
        result += int.to_string(count);
        result += string.from_codepoint(prev.unwrap());
      }
      count = 1;
    }
    prev = some(x);
  }
  if prev != none {
    result += int.to_string(count);
    result += string.from_codepoint(prev.unwrap());
  }
  result
}

fn rle_decode(s: String) -> String {
  let xs = string.to_list(s);
  let mut result = "";
  let mut count = 0;
  let mut prev = none;
  for x in xs {
    if int.is_digit(x) {
      count = int.parse(string.from_codepoint(x)).unwrap();
    } else {
      result += string.repeat(string.from_codepoint(prev.unwrap()), count);
      prev = some(x);
      count = 0;
    }
  }
  if prev != none {
    result += string.repeat(string.from_codepoint(prev.unwrap()), count);
  }
  result
}
```

**Diagnostic:**

```
error: Missing '=' before function body at line 1:36
  --> /tmp/dojo-run-length-encoding-0.almd:1:36
  here: fn rle_encode(s: String) -> String {
  hint: Almide requires '=' before the body. Write: fn rle_encode(...) -> Type = { ... }
  |
1 | fn rle_encode(s: String) -> String {
  |                                    ^
error: Missing '=' before function body at line 25:36
  --> /tmp/dojo-run-length-encoding-0.almd:25:36
  here: fn rle_decode(s: String) -> String {
  hint: Almide requires '=' before the body. Write: fn rle_decode(...) -> Type = { ... }
   |
25 | fn rle_decode(s: String) -> String {
   |                                    ^

2 error(s) found
FAILED: /tmp/dojo-run-length-encoding-0.almd
  parse error: Missing '=' before function body at line 1:36
  parse error: Missing '=' before function body at line 25:36
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-run-length-encoding-0.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (FAIL)

```almide
fn rle_encode(s: String) -> String = {
  let xs = string.to_list(s);
  let mut result = "";
  let mut count = 0;
  let mut prev = none;
  for x in xs {
    if prev == some(x) {
      count += 1;
    } else {
      if prev != none {
        result += int.to_string(count);
        result += string.from_codepoint(prev.unwrap());
      }
      count = 1;
    }
    prev = some(x);
  }
  if prev != none {
    result += int.to_string(count);
    result += string.from_codepoint(prev.unwrap());
  }
  result
}

fn rle_decode(s: String) -> String = {
  let xs = string.to_list(s);
  let mut result = "";
  let mut count = 0;
  let mut prev = none;
  for x in xs {
    if int.is_digit(x) {
      count = int.parse(string.from_codepoint(x)).unwrap();
    } else {
      result += string.repeat(string.from_codepoint(prev.unwrap()), count);
      prev = some(x);
      count = 0;
    }
  }
  if prev != none {
    result += string.repeat(string.from_codepoint(prev.unwrap()), count);
  }
  result
}
```

**Diagnostic:**

```
error: 'let mut' is not valid in Almide
  --> /tmp/dojo-run-length-encoding-1.almd:3:7
  in let mut
  here: let mut result = "";
  hint: Use 'var' for mutable variables. Example: var x = 0
  try:
      var x = 0
  |
3 |   let mut result = "";
  |       ^^^
error: 'let mut' is not valid in Almide
  --> /tmp/dojo-run-length-encoding-1.almd:4:7
  in let mut
  here: let mut count = 0;
  hint: Use 'var' for mutable variables. Example: var x = 0
  try:
      var x = 0
  |
4 |   let mut count = 0;
  |       ^^^
error: 'let mut' is not valid in Almide
  --> /tmp/dojo-run-length-encoding-1.almd:5:7
  in let mut
  here: let mut prev = none;
  hint: Use 'var' for mutable variables. Example: var x = 0
  try:
      var x = 0
  |
5 |   let mut prev = none;
  |       ^^^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-1.almd:7:24
  in if
  here: if prev == some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
  |
7 |     if prev == some(x) {
  |                        ^
error: Assignments return Unit and can't appear here
  --> /tmp/dojo-run-length-encoding-1.almd:8:14
  in assignment-in-expr
  here: count += 1;
  hint: Almide assignment `x = 5` is a statement, not an expression. Use separate statements: `x = 5; let r = x` — or pick the value directly: `let r = 5`.
  |
8 |       count += 1;
  |              ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-1.almd:10:23
  in if
  here: if prev != none {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
10 |       if prev != none {
   |                       ^
error: Assignments return Unit and can't appear here
  --> /tmp/dojo-run-length-encoding-1.almd:11:17
  in assignment-in-expr
  here: result += int.to_string(count);
  hint: Almide assignment `x = 5` is a statement, not an expression. Use separate statements: `x = 5; let r = x` — or pick the value directly: `let r = 5`.
   |
11 |         result += int.to_string(count);
   |                 ^
error: Assignments return Unit and can't appear here
  --> /tmp/dojo-run-length-encoding-1.almd:12:17
  in assignment-in-expr
  here: result += string.from_codepoint(prev.unwrap());
  hint: Almide assignment `x = 5` is a statement, not an expression. Use separate statements: `x = 5; let r = x` — or pick the value directly: `let r = 5`.
   |
12 |         result += string.from_codepoint(prev.unwrap());
   |                 ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-1.almd:18:19
  in if
  here: if prev != none {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
18 |   if prev != none {
   |                   ^
error: Assignments return Unit and can't appear here
  --> /tmp/dojo-run-length-encoding-1.almd:19:13
  in assignment-in-expr
  here: result += int.to_string(count);
  hint: Almide assignment `x = 5` is a statement, not an expression. Use separate statements: `x = 5; let r = x` — or pick the value directly: `let r = 5`.
   |
19 |     result += int.to_string(count);
   |             ^
error: Assignments return Unit and can't appear here
  --> /tmp/dojo-run-length-encoding-1.almd:20:13
  in assignment-in-expr
  here: result += string.from_codepoint(prev.unwrap());
  hint: Almide assignment `x = 5` is a statement, not an expression. Use separate statements: `x = 5; let r = x` — or pick the value directly: `let r = 5`.
   |
20 |     result += string.from_codepoint(prev.unwrap());
   |             ^
error: 'let mut' is not valid in Almide
  --> /tmp/dojo-run-length-encoding-1.almd:27:7
  in let mut
  here: let mut result = "";
  hint: Use 'var' for mutable variables. Example: var x = 0
  try:
      var x = 0
   |
27 |   let mut result = "";
   |       ^^^
error: 'let mut' is not valid in Almide
  --> /tmp/dojo-run-length-encoding-1.almd:28:7
  in let mut
  here: let mut count = 0;
  hint: Use 'var' for mutable variables. Example: var x = 0
  try:
      var x = 0
   |
28 |   let mut count = 0;
   |       ^^^
error: 'let mut' is not valid in Almide
  --> /tmp/dojo-run-length-encoding-1.almd:29:7
  in let mut
  here: let mut prev = none;
  hint: Use 'var' for mutable variables. Example: var x = 0
  try:
      var x = 0
   |
29 |   let mut prev = none;
   |       ^^^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-1.almd:31:24
  in if
  here: if int.is_digit(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
31 |     if int.is_digit(x) {
   |                        ^
error: Assignments return Unit and can't appear here
  --> /tmp/dojo-run-length-encoding-1.almd:34:15
  in assignment-in-expr
  here: result += string.repeat(string.from_codepoint(prev.unwrap()), count);
  hint: Almide assignment `x = 5` is a statement, not an expression. Use separate statements: `x = 5; let r = x` — or pick the value directly: `let r = 5`.
   |
34 |       result += string.repeat(string.from_codepoint(prev.unwrap()), count);
   |               ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-1.almd:39:19
  in if
  here: if prev != none {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
39 |   if prev != none {
   |                   ^
error: Assignments return Unit and can't appear here
  --> /tmp/dojo-run-length-encoding-1.almd:40:13
  in assignment-in-expr
  here: result += string.repeat(string.from_codepoint(prev.unwrap()), count);
  hint: Almide assignment `x = 5` is a statement, not an expression. Use separate statements: `x = 5; let r = x` — or pick the value directly: `let r = 5`.
   |
40 |     result += string.repeat(string.from_codepoint(prev.unwrap()), count);
   |             ^
error[E002]: undefined function 'int.is_digit'
  --> /tmp/dojo-run-length-encoding-1.almd:31:8
  in call to int.is_digit()
  here: if int.is_digit(x) {
  hint: No function 'is_digit' in module 'int'. See docs/CHEATSHEET.md for available functions
   |
31 |     if int.is_digit(x) {
   |        ^^^^^^^^^^^^
error[E005]: argument 'n' expects Int but got String
  --> /tmp/dojo-run-length-encoding-1.almd:32:47
  in call to string.from_codepoint()
  here: count = int.parse(string.from_codepoint(x)).unwrap();
  hint: Fix the argument type. Or use `int.parse(s)` to convert String to Int (returns Result[Int, String])
  try:
      // Try:
      int.parse(x)
   |
32 |       count = int.parse(string.from_codepoint(x)).unwrap();
   |                                               ^
error[E005]: argument 's' expects String but got Option[String]
  --> /tmp/dojo-run-length-encoding-1.almd:32:25
  in call to int.parse()
  here: count = int.parse(string.from_codepoint(x)).unwrap();
  hint: the argument is an Option[String] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
   |
32 |       count = int.parse(string.from_codepoint(x)).unwrap();
   |                         ^^^^^^^^^^^^^^^^^^^^^^^^
error[E002]: undefined method 'unwrap' on result
  --> /tmp/dojo-run-length-encoding-1.almd:32:15
  in method call .unwrap()
  here: count = int.parse(string.from_codepoint(x)).unwrap();
  hint: Almide doesn't use method-call syntax. Write `result.<fn>(x)` (or `x |> result.<fn>`) — there is no method `unwrap` on `result`. Run `almide explain E002` for examples.
   |
32 |       count = int.parse(string.from_codepoint(x)).unwrap();
   |               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

22 error(s) found
FAILED: /tmp/dojo-run-length-encoding-1.almd
  parse error: 'let mut' is not valid in Almide
  parse error: 'let mut' is not valid in Almide
  parse error: 'let mut' is not valid in Almide
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-run-length-encoding-1.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 3 (FAIL)

```almide
fn rle_encode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = none;
  for x in xs {
    if prev == some(x) {
      count += 1;
    } else {
      if prev != none {
        result += int.to_string(count);
        result += string.from_codepoint(prev.unwrap());
      }
      count = 1;
    }
    prev = some(x);
  }
  if prev != none {
    result += int.to_string(count);
    result += string.from_codepoint(prev.unwrap());
  }
  result
}

fn rle_decode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = none;
  for x in xs {
    if int.is_digit(x) {
      count = int.parse(string.from_codepoint(x)).unwrap_or(0);
    } else {
      result += string.repeat(string.from_codepoint(prev.unwrap()), count);
      prev = some(x);
      count = 0;
    }
  }
  if prev != none {
    result += string.repeat(string.from_codepoint(prev.unwrap()), count);
  }
  result
}
```

**Diagnostic:**

```
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-2.almd:7:24
  in if
  here: if prev == some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
  |
7 |     if prev == some(x) {
  |                        ^
error: Assignments return Unit and can't appear here
  --> /tmp/dojo-run-length-encoding-2.almd:8:14
  in assignment-in-expr
  here: count += 1;
  hint: Almide assignment `x = 5` is a statement, not an expression. Use separate statements: `x = 5; let r = x` — or pick the value directly: `let r = 5`.
  |
8 |       count += 1;
  |              ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-2.almd:10:23
  in if
  here: if prev != none {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
10 |       if prev != none {
   |                       ^
error: Assignments return Unit and can't appear here
  --> /tmp/dojo-run-length-encoding-2.almd:11:17
  in assignment-in-expr
  here: result += int.to_string(count);
  hint: Almide assignment `x = 5` is a statement, not an expression. Use separate statements: `x = 5; let r = x` — or pick the value directly: `let r = 5`.
   |
11 |         result += int.to_string(count);
   |                 ^
error: Assignments return Unit and can't appear here
  --> /tmp/dojo-run-length-encoding-2.almd:12:17
  in assignment-in-expr
  here: result += string.from_codepoint(prev.unwrap());
  hint: Almide assignment `x = 5` is a statement, not an expression. Use separate statements: `x = 5; let r = x` — or pick the value directly: `let r = 5`.
   |
12 |         result += string.from_codepoint(prev.unwrap());
   |                 ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-2.almd:18:19
  in if
  here: if prev != none {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
18 |   if prev != none {
   |                   ^
error: Assignments return Unit and can't appear here
  --> /tmp/dojo-run-length-encoding-2.almd:19:13
  in assignment-in-expr
  here: result += int.to_string(count);
  hint: Almide assignment `x = 5` is a statement, not an expression. Use separate statements: `x = 5; let r = x` — or pick the value directly: `let r = 5`.
   |
19 |     result += int.to_string(count);
   |             ^
error: Assignments return Unit and can't appear here
  --> /tmp/dojo-run-length-encoding-2.almd:20:13
  in assignment-in-expr
  here: result += string.from_codepoint(prev.unwrap());
  hint: Almide assignment `x = 5` is a statement, not an expression. Use separate statements: `x = 5; let r = x` — or pick the value directly: `let r = 5`.
   |
20 |     result += string.from_codepoint(prev.unwrap());
   |             ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-2.almd:31:24
  in if
  here: if int.is_digit(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
31 |     if int.is_digit(x) {
   |                        ^
error: Assignments return Unit and can't appear here
  --> /tmp/dojo-run-length-encoding-2.almd:34:15
  in assignment-in-expr
  here: result += string.repeat(string.from_codepoint(prev.unwrap()), count);
  hint: Almide assignment `x = 5` is a statement, not an expression. Use separate statements: `x = 5; let r = x` — or pick the value directly: `let r = 5`.
   |
34 |       result += string.repeat(string.from_codepoint(prev.unwrap()), count);
   |               ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-2.almd:39:19
  in if
  here: if prev != none {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
39 |   if prev != none {
   |                   ^
error: Assignments return Unit and can't appear here
  --> /tmp/dojo-run-length-encoding-2.almd:40:13
  in assignment-in-expr
  here: result += string.repeat(string.from_codepoint(prev.unwrap()), count);
  hint: Almide assignment `x = 5` is a statement, not an expression. Use separate statements: `x = 5; let r = x` — or pick the value directly: `let r = 5`.
   |
40 |     result += string.repeat(string.from_codepoint(prev.unwrap()), count);
   |             ^
error[E002]: undefined function 'int.is_digit'
  --> /tmp/dojo-run-length-encoding-2.almd:31:8
  in call to int.is_digit()
  here: if int.is_digit(x) {
  hint: No function 'is_digit' in module 'int'. See docs/CHEATSHEET.md for available functions
   |
31 |     if int.is_digit(x) {
   |        ^^^^^^^^^^^^
error[E005]: argument 'n' expects Int but got String
  --> /tmp/dojo-run-length-encoding-2.almd:32:47
  in call to string.from_codepoint()
  here: count = int.parse(string.from_codepoint(x)).unwrap_or(0);
  hint: Fix the argument type. Or use `int.parse(s)` to convert String to Int (returns Result[Int, String])
  try:
      // Try:
      int.parse(x)
   |
32 |       count = int.parse(string.from_codepoint(x)).unwrap_or(0);
   |                                               ^
error[E005]: argument 's' expects String but got Option[String]
  --> /tmp/dojo-run-length-encoding-2.almd:32:25
  in call to int.parse()
  here: count = int.parse(string.from_codepoint(x)).unwrap_or(0);
  hint: the argument is an Option[String] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
   |
32 |       count = int.parse(string.from_codepoint(x)).unwrap_or(0);
   |                         ^^^^^^^^^^^^^^^^^^^^^^^^

15 error(s) found
FAILED: /tmp/dojo-run-length-encoding-2.almd
  parse error: if requires 'then', not a brace block
  parse error: Assignments return Unit and can't appear here
  parse error: if requires 'then', not a brace block
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-run-length-encoding-2.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 4 (FAIL)

```almide
fn rle_encode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = none;
  for x in xs {
    if prev == some(x) {
      count += 1;
    } else {
      if prev != none {
        result += int.to_string(count);
        result += string.from_codepoint(prev.unwrap());
      }
      count = 1;
    }
    prev = some(x);
  }
  if prev != none {
    result += int.to_string(count);
    result += string.from_codepoint(prev.unwrap());
  }
  result
}

fn rle_decode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = none;
  for x in xs {
    if int.is_digit(string.from_codepoint(x)) {
      match int.parse(string.from_codepoint(x)) {
        ok(n) => count = n,
        err(_) => count = 0
      }
    } else {
      if prev != none {
        result += string.repeat(string.from_codepoint(prev.unwrap()), count);
      }
      prev = some(x);
      count = 0;
    }
  }
  if prev != none {
    result += string.repeat(string.from_codepoint(prev.unwrap()), count);
  }
  result
}
```

**Diagnostic:**

```
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:7:24
  in if
  here: if prev == some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
  |
7 |     if prev == some(x) {
  |                        ^
error: Assignments return Unit and can't appear here
  --> /tmp/dojo-run-length-encoding-3.almd:8:14
  in assignment-in-expr
  here: count += 1;
  hint: Almide assignment `x = 5` is a statement, not an expression. Use separate statements: `x = 5; let r = x` — or pick the value directly: `let r = 5`.
  |
8 |       count += 1;
  |              ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:10:23
  in if
  here: if prev != none {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
10 |       if prev != none {
   |                       ^
error: Assignments return Unit and can't appear here
  --> /tmp/dojo-run-length-encoding-3.almd:11:17
  in assignment-in-expr
  here: result += int.to_string(count);
  hint: Almide assignment `x = 5` is a statement, not an expression. Use separate statements: `x = 5; let r = x` — or pick the value directly: `let r = 5`.
   |
11 |         result += int.to_string(count);
   |                 ^
error: Assignments return Unit and can't appear here
  --> /tmp/dojo-run-length-encoding-3.almd:12:17
  in assignment-in-expr
  here: result += string.from_codepoint(prev.unwrap());
  hint: Almide assignment `x = 5` is a statement, not an expression. Use separate statements: `x = 5; let r = x` — or pick the value directly: `let r = 5`.
   |
12 |         result += string.from_codepoint(prev.unwrap());
   |                 ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:18:19
  in if
  here: if prev != none {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
18 |   if prev != none {
   |                   ^
error: Assignments return Unit and can't appear here
  --> /tmp/dojo-run-length-encoding-3.almd:19:13
  in assignment-in-expr
  here: result += int.to_string(count);
  hint: Almide assignment `x = 5` is a statement, not an expression. Use separate statements: `x = 5; let r = x` — or pick the value directly: `let r = 5`.
   |
19 |     result += int.to_string(count);
   |             ^
error: Assignments return Unit and can't appear here
  --> /tmp/dojo-run-length-encoding-3.almd:20:13
  in assignment-in-expr
  here: result += string.from_codepoint(prev.unwrap());
  hint: Almide assignment `x = 5` is a statement, not an expression. Use separate statements: `x = 5; let r = x` — or pick the value directly: `let r = 5`.
   |
20 |     result += string.from_codepoint(prev.unwrap());
   |             ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:31:47
  in if
  here: if int.is_digit(string.from_codepoint(x)) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
31 |     if int.is_digit(string.from_codepoint(x)) {
   |                                               ^
error: Expected pattern at line 33:24 (got Eq '=')
  --> /tmp/dojo-run-length-encoding-3.almd:33:24
  here: ok(n) => count = n,
  hint: assignment is a statement, not an expression — a match arm that assigns needs a block body:
    ok(_) => { c = c + 1 }
   |
33 |         ok(n) => count = n,
   |                        ^
error: Expected expression at line 36:7 (got Else 'else')
  --> /tmp/dojo-run-length-encoding-3.almd:36:7
  here: } else {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
36 |     } else {
   |       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:37:23
  in if
  here: if prev != none {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
37 |       if prev != none {
   |                       ^
error: Assignments return Unit and can't appear here
  --> /tmp/dojo-run-length-encoding-3.almd:38:17
  in assignment-in-expr
  here: result += string.repeat(string.from_codepoint(prev.unwrap()), count);
  hint: Almide assignment `x = 5` is a statement, not an expression. Use separate statements: `x = 5; let r = x` — or pick the value directly: `let r = 5`.
   |
38 |         result += string.repeat(string.from_codepoint(prev.unwrap()), count);
   |                 ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 43:3 (got RBrace '}')
  --> /tmp/dojo-run-length-encoding-3.almd:43:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
43 |   }
   |   ^
error[E005]: argument 'n' expects Int but got String
  --> /tmp/dojo-run-length-encoding-3.almd:31:43
  in call to string.from_codepoint()
  here: if int.is_digit(string.from_codepoint(x)) {
  hint: Fix the argument type. Or use `int.parse(s)` to convert String to Int (returns Result[Int, String])
  try:
      // Try:
      int.parse(x)
   |
31 |     if int.is_digit(string.from_codepoint(x)) {
   |                                           ^
error[E002]: undefined function 'int.is_digit'
  --> /tmp/dojo-run-length-encoding-3.almd:31:8
  in call to int.is_digit()
  here: if int.is_digit(string.from_codepoint(x)) {
  hint: No function 'is_digit' in module 'int'. See docs/CHEATSHEET.md for available functions
   |
31 |     if int.is_digit(string.from_codepoint(x)) {
   |        ^^^^^^^^^^^^
error[E003]: undefined variable 'x'
  --> /tmp/dojo-run-length-encoding-3.almd:40:19
  in variable x
  here: prev = some(x);
  hint: Did you mean `s`?
  try:
      s
   |
40 |       prev = some(x);
   |                   ^
error[E001]: type mismatch in fn 'rle_decode': expected String but got Unit
  --> /tmp/dojo-run-length-encoding-3.almd:41:15
  in fn 'rle_decode'
  here: count = 0;
  hint: Fix the expression type or change the expected type
  try:
      // fn body ends with a statement (returns Unit); add a final expression that evaluates to String:
      //   let tmp = <computation>
      //   tmp                            // <-- the returned value
      // Or inline:
      //   <expression>                   // must have type String
   |
41 |       count = 0;
   |               ^
error[E025]: cannot infer a concrete type for binding 'prev' (type Option[Unknown])
  --> /tmp/dojo-run-length-encoding-3.almd:29:14
  in binding 'prev' with an unconstrained type
  here: var prev = none;
  hint: Annotate the binding with the full type, e.g. `let prev: Option[Int] = ...`. An unconstrained slot (such as the error type of a value that is always `ok(...)`, reachable only through an un-exercised branch) cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
  try:
      let prev: Option[Int] = ...
   |
29 |   var prev = none;
   |              ^^^^
error[E025]: cannot infer a concrete type for this expression (type Option[Unknown])
  --> /tmp/dojo-run-length-encoding-3.almd:37:10
  in this expression with an unconstrained type
  here: if prev != none {
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: Option[Int] = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
   |
37 |       if prev != none {
   |          ^^^^

20 error(s) found
FAILED: /tmp/dojo-run-length-encoding-3.almd
  parse error: if requires 'then', not a brace block
  parse error: Assignments return Unit and can't appear here
  parse error: if requires 'then', not a brace block
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-run-length-encoding-3.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
