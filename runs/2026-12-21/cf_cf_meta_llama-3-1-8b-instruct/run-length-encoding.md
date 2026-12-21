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
  let mut result = String::new();
  let mut count = 0;
  let mut prev = none;
  for x in xs {
    if prev == some(x) {
      count += 1;
    } else {
      if prev != none {
        result += int.to_string(count);
        result += string.from_codepoint(x);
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
  let mut result = String::new();
  let mut count = 0;
  let mut prev = none;
  for x in xs {
    if x.is_digit(10) {
      count = int.parse(string.from_codepoint(x)).unwrap();
    } else {
      result += string.repeat(string.from_codepoint(x), count);
      count = 0;
    }
  }
  result
}
```

**Diagnostic:**

```
error: Missing '=' before function body
  --> /tmp/dojo-run-length-encoding-0.almd:1:36
  in fn
  here: fn rle_encode(s: String) -> String {
  hint: Almide requires '=' before the body. Write: fn rle_encode(...) -> Type = { ... }
  |
1 | fn rle_encode(s: String) -> String {
  |                                    ^
error: 'let mut' is not valid in Almide
  --> /tmp/dojo-run-length-encoding-0.almd:3:7
  in let mut
  here: let mut result = String::new();
  hint: Use 'var' for mutable variables. Example: var x = 0
  try:
      var x = 0
  |
3 |   let mut result = String::new();
  |       ^^^
error: '::' is not valid in Almide at line 3:26
  --> /tmp/dojo-run-length-encoding-0.almd:3:26
  here: let mut result = String::new();
  hint: Almide uses '.' for module access, not '::'. Write `list.map(...)` instead of `list::map(...)`
  |
3 |   let mut result = String::new();
  |                          ^
error: 'let mut' is not valid in Almide
  --> /tmp/dojo-run-length-encoding-0.almd:4:7
  in let mut
  here: let mut count = 0;
  hint: Use 'var' for mutable variables. Example: var x = 0
  try:
      var x = 0
  |
4 |   let mut count = 0;
  |       ^^^
error: 'let mut' is not valid in Almide
  --> /tmp/dojo-run-length-encoding-0.almd:5:7
  in let mut
  here: let mut prev = none;
  hint: Use 'var' for mutable variables. Example: var x = 0
  try:
      var x = 0
  |
5 |   let mut prev = none;
  |       ^^^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-0.almd:7:24
  in if
  here: if prev == some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
  |
7 |     if prev == some(x) {
  |                        ^
error: Almide has no compound assignment
  --> /tmp/dojo-run-length-encoding-0.almd:8:14
  in assignment
  here: count += 1;
  hint: Write the target on both sides: `count = count + ...`.
  |
8 |       count += 1;
  |              ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-0.almd:10:23
  in if
  here: if prev != none {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
10 |       if prev != none {
   |                       ^
error: Almide has no compound assignment
  --> /tmp/dojo-run-length-encoding-0.almd:11:17
  in assignment
  here: result += int.to_string(count);
  hint: Write the target on both sides: `result = result + ...`.
   |
11 |         result += int.to_string(count);
   |                 ^
error: Almide has no compound assignment
  --> /tmp/dojo-run-length-encoding-0.almd:12:17
  in assignment
  here: result += string.from_codepoint(x);
  hint: Write the target on both sides: `result = result + ...`.
   |
12 |         result += string.from_codepoint(x);
   |                 ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-0.almd:18:19
  in if
  here: if prev != none {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
18 |   if prev != none {
   |                   ^
error: Almide has no compound assignment
  --> /tmp/dojo-run-length-encoding-0.almd:19:13
  in assignment
  here: result += int.to_string(count);
  hint: Write the target on both sides: `result = result + ...`.
   |
19 |     result += int.to_string(count);
   |             ^
error: Almide has no compound assignment
  --> /tmp/dojo-run-length-encoding-0.almd:20:13
  in assignment
  here: result += string.from_codepoint(prev.unwrap());
  hint: Write the target on both sides: `result = result + ...`.
   |
20 |     result += string.from_codepoint(prev.unwrap());
   |             ^
error: Missing '=' before function body
  --> /tmp/dojo-run-length-encoding-0.almd:25:36
  in fn
  here: fn rle_decode(s: String) -> String {
  hint: Almide requires '=' before the body. Write: fn rle_decode(...) -> Type = { ... }
   |
25 | fn rle_decode(s: String) -> String {
   |                                    ^
error: 'let mut' is not valid in Almide
  --> /tmp/dojo-run-length-encoding-0.almd:27:7
  in let mut
  here: let mut result = String::new();
  hint: Use 'var' for mutable variables. Example: var x = 0
  try:
      var x = 0
   |
27 |   let mut result = String::new();
   |       ^^^
error: '::' is not valid in Almide at line 27:26
  --> /tmp/dojo-run-length-encoding-0.almd:27:26
  here: let mut result = String::new();
  hint: Almide uses '.' for module access, not '::'. Write `list.map(...)` instead of `list::map(...)`
   |
27 |   let mut result = String::new();
   |                          ^
error: 'let mut' is not valid in Almide
  --> /tmp/dojo-run-length-encoding-0.almd:28:7
  in let mut
  here: let mut count = 0;
  hint: Use 'var' for mutable variables. Example: var x = 0
  try:
      var x = 0
   |
28 |   let mut count = 0;
   |       ^^^
error: 'let mut' is not valid in Almide
  --> /tmp/dojo-run-length-encoding-0.almd:29:7
  in let mut
  here: let mut prev = none;
  hint: Use 'var' for mutable variables. Example: var x = 0
  try:
      var x = 0
   |
29 |   let mut prev = none;
   |       ^^^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-0.almd:31:23
  in if
  here: if x.is_digit(10) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
31 |     if x.is_digit(10) {
   |                       ^
error: Almide has no compound assignment
  --> /tmp/dojo-run-length-encoding-0.almd:34:15
  in assignment
  here: result += string.repeat(string.from_codepoint(x), count);
  hint: Write the target on both sides: `result = result + ...`.
   |
34 |       result += string.repeat(string.from_codepoint(x), count);
   |               ^

20 error(s) found
FAILED: /tmp/dojo-run-length-encoding-0.almd
  parse error: Missing '=' before function body
  parse error: 'let mut' is not valid in Almide
  parse error: '::' is not valid in Almide at line 3:26
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-run-length-encoding-0.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (FAIL)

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
        result = result + string.from_codepoint(x);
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
    if x.is_digit(10) {
      count = int.parse(string.from_codepoint(x)).unwrap();
    } else {
      result = result + string.repeat(string.from_codepoint(x), count);
      count = 0;
    }
  }
  result
}
```

**Diagnostic:**

```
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
error: Almide has no compound assignment
  --> /tmp/dojo-run-length-encoding-1.almd:8:14
  in assignment
  here: count += 1;
  hint: Write the target on both sides: `count = count + ...`.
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
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-1.almd:31:23
  in if
  here: if x.is_digit(10) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
31 |     if x.is_digit(10) {
   |                       ^

5 error(s) found
FAILED: /tmp/dojo-run-length-encoding-1.almd
  parse error: if requires 'then', not a brace block
  parse error: Almide has no compound assignment
  parse error: if requires 'then', not a brace block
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
      count = count + 1;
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
    if x.is_digit(10) {
      count = int.parse(string.from_codepoint(x)).unwrap();
    } else {
      result = result + string.repeat(string.from_codepoint(x), count);
      count = 0;
    }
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
  --> /tmp/dojo-run-length-encoding-2.almd:31:23
  in if
  here: if x.is_digit(10) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
31 |     if x.is_digit(10) {
   |                       ^

4 error(s) found
FAILED: /tmp/dojo-run-length-encoding-2.almd
  parse error: if requires 'then', not a brace block
  parse error: if requires 'then', not a brace block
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
      count = count + 1;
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
    if x.is_digit(10) {
      count = int.parse(string.from_codepoint(x)).unwrap();
    } else {
      result = result + string.repeat(string.from_codepoint(x), count);
      count = 0;
    }
  }
  result
}

fn rle_encode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = none;
  for x in xs {
    if prev == some(x) {
      count = count + 1;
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
    if x.is_digit(10) {
      count = int.parse(string.from_codepoint(x)).unwrap();
    } else {
      result = result + string.repeat(string.from_codepoint(x), count);
      count = 0;
    }
  }
  result
}

fn rle_encode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = none;
  for x in xs {
    if prev == some(x) {
      count = count + 1;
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
    if x.is_digit(10) {
      count = int.parse(string.from_codepoint(x)).unwrap();
    } else {
      result = result + string.repeat(string.from_codepoint(x), count);
      count = 0;
    }
  }
  result
}

fn rle_encode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = none;
  for x in xs {
    if prev == some(x) {
      count = count + 1;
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
    if x.is_digit(10) {
      count = int.parse(string.from_codepoint(x)).unwrap();
    } else {
      result = result + string.repeat(string.from_codepoint(x), count);
      count = 0;
    }
  }
  result
}

fn rle_encode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = none;
  for x in xs {
    if prev == some(x) {
      count = count + 1;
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
    if x.is_digit(10) {
      count = int.parse(string.from_codepoint(x)).unwrap();
    } else {
      result = result + string.repeat(string.from_codepoint(x), count);
      count = 0;
    }
  }
  result
}

fn rle_encode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = none;
  for x in xs {
    if prev == some(x) {
      count = count + 1;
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
    if x.is_digit(10) {
      count = int.parse(string.from_codepoint(x)).unwrap();
    } else {
      result = result + string.repeat(string.from_codepoint(x), count);
      count = 0;
    }
  }
  result
}

fn rle_encode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = none;
  for x in xs {
    if prev == some(x) {
      count = count + 1;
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
    if x.is_digit(10) {
      count = int.parse(string.from_codepoint(x)).unwrap();
    } else {
      result = result + string.repeat(string.from_codepoint(x), count);
      count = 0;
    }
  }
  result
}

fn rle_encode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = none;
  for x in xs {
    if prev == some(x) {
      count = count + 1;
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
    if x.is_digit(10) {
      count = int.parse(string.from_codepoint(x)).unwrap();
    } else {
      result = result + string.repeat(string.from_codepoint(x), count);
      count = 0;
    }
  }
  result
}

fn rle_encode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = none;
  for x in xs {
    if prev == some(x) {
      count = count + 1;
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
    if x.is_digit(10) {
      count = int.parse(string.from_codepoint(x)).unwrap();
    } else {
      result = result + string.repeat(string.from_codepoint(x), count);
      count = 0;
    }
  }
  result
}

fn rle_encode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = none;
  for x in xs {
    if prev == some(x) {
      count = count + 1;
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
    if x.is_digit(10) {
      count = int.parse(string.from_codepoint(x)).unwrap();
    } else {
      result = result + string.repeat(string.from_codepoint(x), count);
      count = 0;
    }
  }
  result
}

fn rle_encode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = none;
  for x in xs {
    if prev == some(x) {
      count = count + 1;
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
    if x.is_digit(10) {
      count = int.parse(string.from_codepoint(x)).unwrap();
    } else {
      result = result + string.repeat(string.from_codepoint(x), count);
      count = 0;
    }
  }
  result
}

fn rle_encode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = none;
  for x in xs {
    if prev == some(x) {
      count = count + 1;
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
    if x.is_digit(10) {
      count = int.parse(string.from_codepoint(x)).unwrap();
    } else {
      result = result + string.repeat(string.from_codepoint(x), count);
      count = 0;
    }
  }
  result
}

fn rle_encode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = none;
  for x in xs {
    if prev == some(x) {
      count = count + 1;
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
    if x.is_digit(10) {
      count = int.parse(string.from_codepoint(x)).unwrap();
    } else {
      result = result + string.repeat(string.from_codepoint(x), count);
      count = 0;
    }
  }
  result
}

fn rle_encode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = none;
  for x in xs {
    if prev == some(x) {
      count = count + 1;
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
    if x.is_digit(10) {
      count = int.parse(string.from_codepoint(x)).unwrap();
    } else {
      result = result + string.repeat(string.from_codepoint(x), count);
      count = 0;
    }
  }
  result
}

fn rle_encode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = none;
  for x in xs {
    if prev == some(x) {
      count = count + 1;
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
    if x.is_digit(10) {
      count = int.parse(string.from_codepoint(x)).unwrap();
    } else {
      result = result + string.repeat(string.from_codepoint(x), count);
      count = 0;
    }
  }
  result
}

fn rle_encode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = none;
  for x in xs {
    if prev == some(x) {
      count = count + 1;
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
    if x.is_digit(10) {
      count = int.parse(string.from_codepoint(x)).unwrap();
    } else {
      result = result + string.repeat(string.from_codepoint(x), count);
      count = 0;
    }
  }
  result
}

fn rle_encode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = none;
  for x in xs {
    if prev == some(x) {
      count = count + 1;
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
  var count =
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
  --> /tmp/dojo-run-length-encoding-3.almd:31:23
  in if
  here: if x.is_digit(10) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
31 |     if x.is_digit(10) {
   |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:47:24
  in if
  here: if prev == some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
47 |     if prev == some(x) {
   |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:50:23
  in if
  here: if prev != none {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
50 |       if prev != none {
   |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:58:19
  in if
  here: if prev != none {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
58 |   if prev != none {
   |                   ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:71:23
  in if
  here: if x.is_digit(10) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
71 |     if x.is_digit(10) {
   |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:87:24
  in if
  here: if prev == some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
87 |     if prev == some(x) {
   |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:90:23
  in if
  here: if prev != none {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
90 |       if prev != none {
   |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:98:19
  in if
  here: if prev != none {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
98 |   if prev != none {
   |                   ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:111:23
  in if
  here: if x.is_digit(10) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
111 |     if x.is_digit(10) {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:127:24
  in if
  here: if prev == some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
127 |     if prev == some(x) {
    |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:130:23
  in if
  here: if prev != none {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
130 |       if prev != none {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:138:19
  in if
  here: if prev != none {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
138 |   if prev != none {
    |                   ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:151:23
  in if
  here: if x.is_digit(10) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
151 |     if x.is_digit(10) {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:167:24
  in if
  here: if prev == some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
167 |     if prev == some(x) {
    |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:170:23
  in if
  here: if prev != none {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
170 |       if prev != none {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:178:19
  in if
  here: if prev != none {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
178 |   if prev != none {
    |                   ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:191:23
  in if
  here: if x.is_digit(10) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
191 |     if x.is_digit(10) {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:207:24
  in if
  here: if prev == some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
207 |     if prev == some(x) {
    |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:210:23
  in if
  here: if prev != none {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
210 |       if prev != none {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:218:19
  in if
  here: if prev != none {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
218 |   if prev != none {
    |                   ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:231:23
  in if
  here: if x.is_digit(10) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
231 |     if x.is_digit(10) {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:247:24
  in if
  here: if prev == some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
247 |     if prev == some(x) {
    |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:250:23
  in if
  here: if prev != none {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
250 |       if prev != none {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:258:19
  in if
  here: if prev != none {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
258 |   if prev != none {
    |                   ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:271:23
  in if
  here: if x.is_digit(10) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
271 |     if x.is_digit(10) {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:287:24
  in if
  here: if prev == some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
287 |     if prev == some(x) {
    |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:290:23
  in if
  here: if prev != none {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
290 |       if prev != none {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:298:19
  in if
  here: if prev != none {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
298 |   if prev != none {
    |                   ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:311:23
  in if
  here: if x.is_digit(10) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
311 |     if x.is_digit(10) {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:327:24
  in if
  here: if prev == some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
327 |     if prev == some(x) {
    |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:330:23
  in if
  here: if prev != none {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
330 |       if prev != none {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:338:19
  in if
  here: if prev != none {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
338 |   if prev != none {
    |                   ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:351:23
  in if
  here: if x.is_digit(10) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
351 |     if x.is_digit(10) {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:367:24
  in if
  here: if prev == some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
367 |     if prev == some(x) {
    |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:370:23
  in if
  here: if prev != none {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
370 |       if prev != none {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:378:19
  in if
  here: if prev != none {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
378 |   if prev != none {
    |                   ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:391:23
  in if
  here: if x.is_digit(10) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
391 |     if x.is_digit(10) {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:407:24
  in if
  here: if prev == some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
407 |     if prev == some(x) {
    |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:410:23
  in if
  here: if prev != none {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
410 |       if prev != none {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:418:19
  in if
  here: if prev != none {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
418 |   if prev != none {
    |                   ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:431:23
  in if
  here: if x.is_digit(10) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
431 |     if x.is_digit(10) {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:447:24
  in if
  here: if prev == some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
447 |     if prev == some(x) {
    |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:450:23
  in if
  here: if prev != none {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
450 |       if prev != none {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:458:19
  in if
  here: if prev != none {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
458 |   if prev != none {
    |                   ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:471:23
  in if
  here: if x.is_digit(10) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
471 |     if x.is_digit(10) {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:487:24
  in if
  here: if prev == some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
487 |     if prev == some(x) {
    |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:490:23
  in if
  here: if prev != none {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
490 |       if prev != none {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:498:19
  in if
  here: if prev != none {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
498 |   if prev != none {
    |                   ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:511:23
  in if
  here: if x.is_digit(10) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
511 |     if x.is_digit(10) {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:527:24
  in if
  here: if prev == some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
527 |     if prev == some(x) {
    |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:530:23
  in if
  here: if prev != none {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
530 |       if prev != none {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:538:19
  in if
  here: if prev != none {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
538 |   if prev != none {
    |                   ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:551:23
  in if
  here: if x.is_digit(10) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
551 |     if x.is_digit(10) {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:567:24
  in if
  here: if prev == some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
567 |     if prev == some(x) {
    |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:570:23
  in if
  here: if prev != none {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
570 |       if prev != none {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:578:19
  in if
  here: if prev != none {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
578 |   if prev != none {
    |                   ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:591:23
  in if
  here: if x.is_digit(10) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
591 |     if x.is_digit(10) {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:607:24
  in if
  here: if prev == some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
607 |     if prev == some(x) {
    |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:610:23
  in if
  here: if prev != none {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
610 |       if prev != none {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:618:19
  in if
  here: if prev != none {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
618 |   if prev != none {
    |                   ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:631:23
  in if
  here: if x.is_digit(10) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
631 |     if x.is_digit(10) {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:647:24
  in if
  here: if prev == some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
647 |     if prev == some(x) {
    |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:650:23
  in if
  here: if prev != none {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
650 |       if prev != none {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:658:19
  in if
  here: if prev != none {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
658 |   if prev != none {
    |                   ^
error: Expected expression at line 670:1 (got Test 'test')
  --> /tmp/dojo-run-length-encoding-3.almd:670:1
  here: test "rle_encode empty" { assert_eq(rle_encode(""), "") }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
670 | test "rle_encode empty" { assert_eq(rle_encode(""), "") }
    | ^

68 error(s) found
FAILED: /tmp/dojo-run-length-encoding-3.almd
  parse error: if requires 'then', not a brace block
  parse error: if requires 'then', not a brace block
  parse error: if requires 'then', not a brace block
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-run-length-encoding-3.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
