# run-length-encoding

- **model**: `cf:@cf/meta/llama-3.1-8b-instruct`
- **state**: `measured`
- **success**: no
- **retries**: 3
- **category**: type-error
- **diagnostic code**: `E005`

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
    if int.parse(x) == ok(count) {
      count = int.parse(x).unwrap();
    } else {
      result += string.repeat(string.from_codepoint(prev.unwrap()), count);
      count = 0;
    }
    prev = some(x);
  }
  if count != 0 {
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
    if int.parse(x) == ok(count) {
      count = int.parse(x).unwrap();
    } else {
      result += string.repeat(string.from_codepoint(prev.unwrap()), count);
      count = 0;
    }
    prev = some(x);
  }
  if count != 0 {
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
  --> /tmp/dojo-run-length-encoding-1.almd:31:34
  in if
  here: if int.parse(x) == ok(count) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
31 |     if int.parse(x) == ok(count) {
   |                                  ^
error: Assignments return Unit and can't appear here
  --> /tmp/dojo-run-length-encoding-1.almd:34:15
  in assignment-in-expr
  here: result += string.repeat(string.from_codepoint(prev.unwrap()), count);
  hint: Almide assignment `x = 5` is a statement, not an expression. Use separate statements: `x = 5; let r = x` — or pick the value directly: `let r = 5`.
   |
34 |       result += string.repeat(string.from_codepoint(prev.unwrap()), count);
   |               ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-1.almd:39:17
  in if
  here: if count != 0 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
39 |   if count != 0 {
   |                 ^
error: Assignments return Unit and can't appear here
  --> /tmp/dojo-run-length-encoding-1.almd:40:13
  in assignment-in-expr
  here: result += string.repeat(string.from_codepoint(prev.unwrap()), count);
  hint: Almide assignment `x = 5` is a statement, not an expression. Use separate statements: `x = 5; let r = x` — or pick the value directly: `let r = 5`.
   |
40 |     result += string.repeat(string.from_codepoint(prev.unwrap()), count);
   |             ^
error[E002]: undefined method 'unwrap' on result
  --> /tmp/dojo-run-length-encoding-1.almd:32:15
  in method call .unwrap()
  here: count = int.parse(x).unwrap();
  hint: Almide doesn't use method-call syntax. Write `result.<fn>(x)` (or `x |> result.<fn>`) — there is no method `unwrap` on `result`. Run `almide explain E002` for examples.
   |
32 |       count = int.parse(x).unwrap();
   |               ^^^^^^^^^^^^^^^^^^^^^

19 error(s) found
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
        result = result + int.to_string(count);
        result = result + string.from_codepoint(prev.unwrap());
      }
      count = 1;
    }
    prev = some(x);
  }
  if prev != none {
    result = result + int.to_string(count);
    result = result + string.from_codepoint(prev.unwrap());
  }
  result
}

fn rle_decode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = none;
  for x in xs {
    if int.parse(x) == ok(count) {
      count = int.parse(x).unwrap();
    } else {
      result = result + string.repeat(string.from_codepoint(prev.unwrap()), count);
      count = 0;
    }
    prev = some(x);
  }
  if count != 0 {
    result = result + string.repeat(string.from_codepoint(prev.unwrap()), count);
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
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-2.almd:31:34
  in if
  here: if int.parse(x) == ok(count) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
31 |     if int.parse(x) == ok(count) {
   |                                  ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-2.almd:39:17
  in if
  here: if count != 0 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
39 |   if count != 0 {
   |                 ^
error[E002]: undefined method 'unwrap' on option
  --> /tmp/dojo-run-length-encoding-2.almd:12:49
  in method call .unwrap()
  here: result = result + string.from_codepoint(prev.unwrap());
  hint: Almide doesn't use method-call syntax. Write `option.<fn>(x)` (or `x |> option.<fn>`) — there is no method `unwrap` on `option`. Run `almide explain E002` for examples.
   |
12 |         result = result + string.from_codepoint(prev.unwrap());
   |                                                 ^^^^^^^^^^^^^
error: operator '+' requires numeric, String, or List types but got String and Option[String]
  --> /tmp/dojo-run-length-encoding-2.almd:12:49
  in operator +
  here: result = result + string.from_codepoint(prev.unwrap());
  hint: Use + with numeric types, String, List, or Bytes
   |
12 |         result = result + string.from_codepoint(prev.unwrap());
   |                                                 ^^^^
error[E002]: undefined method 'unwrap' on option
  --> /tmp/dojo-run-length-encoding-2.almd:20:45
  in method call .unwrap()
  here: result = result + string.from_codepoint(prev.unwrap());
  hint: Almide doesn't use method-call syntax. Write `option.<fn>(x)` (or `x |> option.<fn>`) — there is no method `unwrap` on `option`. Run `almide explain E002` for examples.
   |
20 |     result = result + string.from_codepoint(prev.unwrap());
   |                                             ^^^^^^^^^^^^^
error: operator '+' requires numeric, String, or List types but got String and Option[String]
  --> /tmp/dojo-run-length-encoding-2.almd:20:45
  in operator +
  here: result = result + string.from_codepoint(prev.unwrap());
  hint: Use + with numeric types, String, List, or Bytes
   |
20 |     result = result + string.from_codepoint(prev.unwrap());
   |                                             ^^^^
error[E002]: undefined method 'unwrap' on result
  --> /tmp/dojo-run-length-encoding-2.almd:32:15
  in method call .unwrap()
  here: count = int.parse(x).unwrap();
  hint: Almide doesn't use method-call syntax. Write `result.<fn>(x)` (or `x |> result.<fn>`) — there is no method `unwrap` on `result`. Run `almide explain E002` for examples.
   |
32 |       count = int.parse(x).unwrap();
   |               ^^^^^^^^^^^^^^^^^^^^^
error[E002]: undefined method 'unwrap' on option
  --> /tmp/dojo-run-length-encoding-2.almd:34:61
  in method call .unwrap()
  here: result = result + string.repeat(string.from_codepoint(prev.unwrap()), count);
  hint: Almide doesn't use method-call syntax. Write `option.<fn>(x)` (or `x |> option.<fn>`) — there is no method `unwrap` on `option`. Run `almide explain E002` for examples.
   |
34 |       result = result + string.repeat(string.from_codepoint(prev.unwrap()), count);
   |                                                             ^^^^^^^^^^^^^
error[E005]: argument 's' expects String but got Option[String]
  --> /tmp/dojo-run-length-encoding-2.almd:34:39
  in call to string.repeat()
  here: result = result + string.repeat(string.from_codepoint(prev.unwrap()), count);
  hint: the argument is an Option[String] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
   |
34 |       result = result + string.repeat(string.from_codepoint(prev.unwrap()), count);
   |                                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E002]: undefined method 'unwrap' on option
  --> /tmp/dojo-run-length-encoding-2.almd:40:59
  in method call .unwrap()
  here: result = result + string.repeat(string.from_codepoint(prev.unwrap()), count);
  hint: Almide doesn't use method-call syntax. Write `option.<fn>(x)` (or `x |> option.<fn>`) — there is no method `unwrap` on `option`. Run `almide explain E002` for examples.
   |
40 |     result = result + string.repeat(string.from_codepoint(prev.unwrap()), count);
   |                                                           ^^^^^^^^^^^^^
error[E005]: argument 's' expects String but got Option[String]
  --> /tmp/dojo-run-length-encoding-2.almd:40:37
  in call to string.repeat()
  here: result = result + string.repeat(string.from_codepoint(prev.unwrap()), count);
  hint: the argument is an Option[String] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
   |
40 |     result = result + string.repeat(string.from_codepoint(prev.unwrap()), count);
   |                                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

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
        result = result + int.to_string(count);
        result = result + string.from_codepoint(prev.unwrap_or(""));
      }
      count = 1;
    }
    prev = some(x);
  }
  if prev != none {
    result = result + int.to_string(count);
    result = result + string.from_codepoint(prev.unwrap_or(""));
  }
  result
}

fn rle_decode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = none;
  for x in xs {
    match int.parse(x) {
      ok(c) => {
        count = c;
      }
      err(_) => {
        result = result + string.repeat(string.from_codepoint(prev.unwrap_or("")), count);
        count = 0;
      }
    }
    prev = some(x);
  }
  if count != 0 {
    result = result + string.repeat(string.from_codepoint(prev.unwrap_or("")), count);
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
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:42:17
  in if
  here: if count != 0 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
42 |   if count != 0 {
   |                 ^
error[E005]: argument 'n' expects Int but got String
  --> /tmp/dojo-run-length-encoding-3.almd:12:49
  in call to string.from_codepoint()
  here: result = result + string.from_codepoint(prev.unwrap_or(""));
  hint: Fix the argument type. Or use `int.parse(s)` to convert String to Int (returns Result[Int, String])
  try:
      // Try:
      int.parse(prev.unwrap_or(""))
   |
12 |         result = result + string.from_codepoint(prev.unwrap_or(""));
   |                                                 ^^^^^^^^^^^^^^^^^^
error: operator '+' requires numeric, String, or List types but got String and Option[String]
  --> /tmp/dojo-run-length-encoding-3.almd:12:49
  in operator +
  here: result = result + string.from_codepoint(prev.unwrap_or(""));
  hint: Use + with numeric types, String, List, or Bytes
   |
12 |         result = result + string.from_codepoint(prev.unwrap_or(""));
   |                                                 ^^^^^^^^^^^^^^^^^^
error[E005]: argument 'n' expects Int but got String
  --> /tmp/dojo-run-length-encoding-3.almd:20:45
  in call to string.from_codepoint()
  here: result = result + string.from_codepoint(prev.unwrap_or(""));
  hint: Fix the argument type. Or use `int.parse(s)` to convert String to Int (returns Result[Int, String])
  try:
      // Try:
      int.parse(prev.unwrap_or(""))
   |
20 |     result = result + string.from_codepoint(prev.unwrap_or(""));
   |                                             ^^^^^^^^^^^^^^^^^^
error: operator '+' requires numeric, String, or List types but got String and Option[String]
  --> /tmp/dojo-run-length-encoding-3.almd:20:45
  in operator +
  here: result = result + string.from_codepoint(prev.unwrap_or(""));
  hint: Use + with numeric types, String, List, or Bytes
   |
20 |     result = result + string.from_codepoint(prev.unwrap_or(""));
   |                                             ^^^^^^^^^^^^^^^^^^
error[E005]: argument 'n' expects Int but got String
  --> /tmp/dojo-run-length-encoding-3.almd:36:63
  in call to string.from_codepoint()
  here: result = result + string.repeat(string.from_codepoint(prev.unwrap_or("")), count);
  hint: Fix the argument type. Or use `int.parse(s)` to convert String to Int (returns Result[Int, String])
  try:
      // Try:
      int.parse(prev.unwrap_or(""))
   |
36 |         result = result + string.repeat(string.from_codepoint(prev.unwrap_or("")), count);
   |                                                               ^^^^^^^^^^^^^^^^^^
error[E005]: argument 's' expects String but got Option[String]
  --> /tmp/dojo-run-length-encoding-3.almd:36:41
  in call to string.repeat()
  here: result = result + string.repeat(string.from_codepoint(prev.unwrap_or("")), count);
  hint: the argument is an Option[String] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
   |
36 |         result = result + string.repeat(string.from_codepoint(prev.unwrap_or("")), count);
   |                                         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E005]: argument 'n' expects Int but got String
  --> /tmp/dojo-run-length-encoding-3.almd:43:59
  in call to string.from_codepoint()
  here: result = result + string.repeat(string.from_codepoint(prev.unwrap_or("")), count);
  hint: Fix the argument type. Or use `int.parse(s)` to convert String to Int (returns Result[Int, String])
  try:
      // Try:
      int.parse(prev.unwrap_or(""))
   |
43 |     result = result + string.repeat(string.from_codepoint(prev.unwrap_or("")), count);
   |                                                           ^^^^^^^^^^^^^^^^^^
error[E005]: argument 's' expects String but got Option[String]
  --> /tmp/dojo-run-length-encoding-3.almd:43:37
  in call to string.repeat()
  here: result = result + string.repeat(string.from_codepoint(prev.unwrap_or("")), count);
  hint: the argument is an Option[String] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
   |
43 |     result = result + string.repeat(string.from_codepoint(prev.unwrap_or("")), count);
   |                                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

13 error(s) found
FAILED: /tmp/dojo-run-length-encoding-3.almd
  parse error: if requires 'then', not a brace block
  parse error: Assignments return Unit and can't appear here
  parse error: if requires 'then', not a brace block
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-run-length-encoding-3.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
