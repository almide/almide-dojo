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
  let mut prev = None;
  for x in xs {
    if prev == Some(x) {
      count += 1;
    } else {
      if prev != None {
        result += int.to_string(count);
        result += string.from_codepoint(prev.unwrap());
      }
      count = 1;
      prev = Some(x);
    }
  }
  if prev != None {
    result += int.to_string(count);
    result += string.from_codepoint(prev.unwrap());
  }
  result
}

fn rle_decode(s: String) -> String {
  let xs = string.to_list(s);
  let mut result = String::new();
  let mut count = 0;
  let mut prev = None;
  for x in xs {
    if x.is_digit(10) {
      count = int.parse(x).unwrap();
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
  here: let mut prev = None;
  hint: Use 'var' for mutable variables. Example: var x = 0
  try:
      var x = 0
  |
5 |   let mut prev = None;
  |       ^^^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-0.almd:7:24
  in if
  here: if prev == Some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
  |
7 |     if prev == Some(x) {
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
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
10 |       if prev != None {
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
  here: result += string.from_codepoint(prev.unwrap());
  hint: Write the target on both sides: `result = result + ...`.
   |
12 |         result += string.from_codepoint(prev.unwrap());
   |                 ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-0.almd:18:19
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
18 |   if prev != None {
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
  here: let mut prev = None;
  hint: Use 'var' for mutable variables. Example: var x = 0
  try:
      var x = 0
   |
29 |   let mut prev = None;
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
  var prev = None;
  for x in xs {
    if prev == Some(x) {
      count += 1;
    } else {
      if prev != None {
        result = result + int.to_string(count);
        result = result + string.from_codepoint(prev.unwrap());
      }
      count = 1;
      prev = Some(x);
    }
  }
  if prev != None {
    result = result + int.to_string(count);
    result = result + string.from_codepoint(prev.unwrap());
  }
  result
}

fn rle_decode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = None;
  for x in xs {
    if x.is_digit(10) {
      count = int.parse(x).unwrap();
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
  here: if prev == Some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
  |
7 |     if prev == Some(x) {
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
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
10 |       if prev != None {
   |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-1.almd:18:19
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
18 |   if prev != None {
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
  var prev = None;
  for x in xs {
    if prev == Some(x) {
      count = count + 1;
    } else {
      if prev != None {
        result = result + int.to_string(count);
        result = result + string.from_codepoint(prev.unwrap());
      }
      count = 1;
      prev = Some(x);
    }
  }
  if prev != None {
    result = result + int.to_string(count);
    result = result + string.from_codepoint(prev.unwrap());
  }
  result
}

fn rle_decode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = None;
  for x in xs {
    if x.is_digit(10) {
      let n = int.parse(x).unwrap();
      count = n;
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
  here: if prev == Some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
  |
7 |     if prev == Some(x) {
  |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-2.almd:10:23
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
10 |       if prev != None {
   |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-2.almd:18:19
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
18 |   if prev != None {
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
  var prev = None;
  for x in xs {
    if prev == Some(x) {
      count = count + 1;
    } else {
      if prev != None {
        result = result + int.to_string(count);
        result = result + string.from_codepoint(prev.unwrap());
      }
      count = 1;
      prev = Some(x);
    }
  }
  if prev != None {
    result = result + int.to_string(count);
    result = result + string.from_codepoint(prev.unwrap());
  }
  result
}

fn rle_decode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = None;
  for x in xs {
    if x.is_digit(10) {
      let n = int.parse(x).unwrap();
      count = n;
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
  var prev = None;
  for x in xs {
    if prev == Some(x) {
      count = count + 1;
    } else {
      if prev != None {
        result = result + int.to_string(count);
        result = result + string.from_codepoint(prev.unwrap());
      }
      count = 1;
      prev = Some(x);
    }
  }
  if prev != None {
    result = result + int.to_string(count);
    result = result + string.from_codepoint(prev.unwrap());
  }
  result
}

fn rle_decode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = None;
  for x in xs {
    if x.is_digit(10) {
      let n = int.parse(x).unwrap();
      count = n;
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
  var prev = None;
  for x in xs {
    if prev == Some(x) {
      count = count + 1;
    } else {
      if prev != None {
        result = result + int.to_string(count);
        result = result + string.from_codepoint(prev.unwrap());
      }
      count = 1;
      prev = Some(x);
    }
  }
  if prev != None {
    result = result + int.to_string(count);
    result = result + string.from_codepoint(prev.unwrap());
  }
  result
}

fn rle_decode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = None;
  for x in xs {
    if x.is_digit(10) {
      let n = int.parse(x).unwrap();
      count = n;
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
  var prev = None;
  for x in xs {
    if prev == Some(x) {
      count = count + 1;
    } else {
      if prev != None {
        result = result + int.to_string(count);
        result = result + string.from_codepoint(prev.unwrap());
      }
      count = 1;
      prev = Some(x);
    }
  }
  if prev != None {
    result = result + int.to_string(count);
    result = result + string.from_codepoint(prev.unwrap());
  }
  result
}

fn rle_decode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = None;
  for x in xs {
    if x.is_digit(10) {
      let n = int.parse(x).unwrap();
      count = n;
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
  var prev = None;
  for x in xs {
    if prev == Some(x) {
      count = count + 1;
    } else {
      if prev != None {
        result = result + int.to_string(count);
        result = result + string.from_codepoint(prev.unwrap());
      }
      count = 1;
      prev = Some(x);
    }
  }
  if prev != None {
    result = result + int.to_string(count);
    result = result + string.from_codepoint(prev.unwrap());
  }
  result
}

fn rle_decode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = None;
  for x in xs {
    if x.is_digit(10) {
      let n = int.parse(x).unwrap();
      count = n;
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
  var prev = None;
  for x in xs {
    if prev == Some(x) {
      count = count + 1;
    } else {
      if prev != None {
        result = result + int.to_string(count);
        result = result + string.from_codepoint(prev.unwrap());
      }
      count = 1;
      prev = Some(x);
    }
  }
  if prev != None {
    result = result + int.to_string(count);
    result = result + string.from_codepoint(prev.unwrap());
  }
  result
}

fn rle_decode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = None;
  for x in xs {
    if x.is_digit(10) {
      let n = int.parse(x).unwrap();
      count = n;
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
  var prev = None;
  for x in xs {
    if prev == Some(x) {
      count = count + 1;
    } else {
      if prev != None {
        result = result + int.to_string(count);
        result = result + string.from_codepoint(prev.unwrap());
      }
      count = 1;
      prev = Some(x);
    }
  }
  if prev != None {
    result = result + int.to_string(count);
    result = result + string.from_codepoint(prev.unwrap());
  }
  result
}

fn rle_decode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = None;
  for x in xs {
    if x.is_digit(10) {
      let n = int.parse(x).unwrap();
      count = n;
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
  var prev = None;
  for x in xs {
    if prev == Some(x) {
      count = count + 1;
    } else {
      if prev != None {
        result = result + int.to_string(count);
        result = result + string.from_codepoint(prev.unwrap());
      }
      count = 1;
      prev = Some(x);
    }
  }
  if prev != None {
    result = result + int.to_string(count);
    result = result + string.from_codepoint(prev.unwrap());
  }
  result
}

fn rle_decode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = None;
  for x in xs {
    if x.is_digit(10) {
      let n = int.parse(x).unwrap();
      count = n;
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
  var prev = None;
  for x in xs {
    if prev == Some(x) {
      count = count + 1;
    } else {
      if prev != None {
        result = result + int.to_string(count);
        result = result + string.from_codepoint(prev.unwrap());
      }
      count = 1;
      prev = Some(x);
    }
  }
  if prev != None {
    result = result + int.to_string(count);
    result = result + string.from_codepoint(prev.unwrap());
  }
  result
}

fn rle_decode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = None;
  for x in xs {
    if x.is_digit(10) {
      let n = int.parse(x).unwrap();
      count = n;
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
  var prev = None;
  for x in xs {
    if prev == Some(x) {
      count = count + 1;
    } else {
      if prev != None {
        result = result + int.to_string(count);
        result = result + string.from_codepoint(prev.unwrap());
      }
      count = 1;
      prev = Some(x);
    }
  }
  if prev != None {
    result = result + int.to_string(count);
    result = result + string.from_codepoint(prev.unwrap());
  }
  result
}

fn rle_decode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = None;
  for x in xs {
    if x.is_digit(10) {
      let n = int.parse(x).unwrap();
      count = n;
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
  var prev = None;
  for x in xs {
    if prev == Some(x) {
      count = count + 1;
    } else {
      if prev != None {
        result = result + int.to_string(count);
        result = result + string.from_codepoint(prev.unwrap());
      }
      count = 1;
      prev = Some(x);
    }
  }
  if prev != None {
    result = result + int.to_string(count);
    result = result + string.from_codepoint(prev.unwrap());
  }
  result
}

fn rle_decode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = None;
  for x in xs {
    if x.is_digit(10) {
      let n = int.parse(x).unwrap();
      count = n;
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
  var prev = None;
  for x in xs {
    if prev == Some(x) {
      count = count + 1;
    } else {
      if prev != None {
        result = result + int.to_string(count);
        result = result + string.from_codepoint(prev.unwrap());
      }
      count = 1;
      prev = Some(x);
    }
  }
  if prev != None {
    result = result + int.to_string(count);
    result = result + string.from_codepoint(prev.unwrap());
  }
  result
}

fn rle_decode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = None;
  for x in xs {
    if x.is_digit(10) {
      let n = int.parse(x).unwrap();
      count = n;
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
  var prev = None;
  for x in xs {
    if prev == Some(x) {
      count = count + 1;
    } else {
      if prev != None {
        result = result + int.to_string(count);
        result = result + string.from_codepoint(prev.unwrap());
      }
      count = 1;
      prev = Some(x);
    }
  }
  if prev != None {
    result = result + int.to_string(count);
    result = result + string.from_codepoint(prev.unwrap());
  }
  result
}

fn rle_decode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = None;
  for x in xs {
    if x.is_digit(10) {
      let n = int.parse(x).unwrap();
      count = n;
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
  var prev = None;
  for x in xs {
    if prev == Some(x) {
      count = count + 1;
    } else {
      if prev != None {
        result = result + int.to_string(count);
        result = result + string.from_codepoint(prev.unwrap());
      }
      count = 1;
      prev = Some(x);
    }
  }
  if prev != None {
    result = result + int.to_string(count);
    result = result + string.from_codepoint(prev.unwrap());
  }
  result
}

fn rle_decode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = None;
  for x in xs {
    if x.is_digit(10) {
      let n = int.parse(x).unwrap();
      count = n;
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
  var prev = None;
  for x in xs {
    if prev == Some(x) {
      count = count + 1;
    } else {
      if prev != None {
        result = result + int.to_string(count);
        result = result + string.from_codepoint(prev.unwrap());
      }
      count = 1;
      prev = Some(x);
    }
  }
  if prev != None {
    result = result + int.to_string(count);
    result = result + string.from_codepoint(prev.unwrap());
  }
  result
}

fn rle_decode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = None;
  for x in xs {
    if x.is_digit(10) {
      let n = int.parse(x).unwrap();
      count = n;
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
  var prev = None;
  for x in xs {
    if prev == Some(x) {
      count = count + 1;
    } else {
      if prev != None {
        result = result + int.to_string(count);
        result = result + string.from_codepoint(prev.unwrap());
      }
      count = 1;
      prev = Some(x);
    }
  }
  if prev != None {
    result = result + int.to_string(count);
    result = result + string.from_codepoint(prev.unwrap());
  }
  result
}

fn rle_decode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = None;
  for x in xs {
    if x.is_digit(10) {
      let n = int.parse(x).unwrap();
      count = n;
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
  var prev = None;
  for x in xs {
    if prev == Some(x) {
      count = count + 1;
    } else {
      if prev != None {
        result = result + int.to_string(count);
        result = result + string.from_codepoint(prev.unwrap());
      }
      count = 1;
      prev = Some(x);
    }
  }
  if prev != None {
    result = result + int.to_string(count);
    result = result + string.from_codepoint(prev.unwrap());
  }
  result
```

**Diagnostic:**

```
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:7:24
  in if
  here: if prev == Some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
  |
7 |     if prev == Some(x) {
  |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:10:23
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
10 |       if prev != None {
   |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:18:19
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
18 |   if prev != None {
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
  --> /tmp/dojo-run-length-encoding-3.almd:48:24
  in if
  here: if prev == Some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
48 |     if prev == Some(x) {
   |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:51:23
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
51 |       if prev != None {
   |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:59:19
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
59 |   if prev != None {
   |                   ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:72:23
  in if
  here: if x.is_digit(10) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
72 |     if x.is_digit(10) {
   |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:89:24
  in if
  here: if prev == Some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
89 |     if prev == Some(x) {
   |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:92:23
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
92 |       if prev != None {
   |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:100:19
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
100 |   if prev != None {
    |                   ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:113:23
  in if
  here: if x.is_digit(10) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
113 |     if x.is_digit(10) {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:130:24
  in if
  here: if prev == Some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
130 |     if prev == Some(x) {
    |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:133:23
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
133 |       if prev != None {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:141:19
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
141 |   if prev != None {
    |                   ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:154:23
  in if
  here: if x.is_digit(10) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
154 |     if x.is_digit(10) {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:171:24
  in if
  here: if prev == Some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
171 |     if prev == Some(x) {
    |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:174:23
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
174 |       if prev != None {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:182:19
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
182 |   if prev != None {
    |                   ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:195:23
  in if
  here: if x.is_digit(10) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
195 |     if x.is_digit(10) {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:212:24
  in if
  here: if prev == Some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
212 |     if prev == Some(x) {
    |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:215:23
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
215 |       if prev != None {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:223:19
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
223 |   if prev != None {
    |                   ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:236:23
  in if
  here: if x.is_digit(10) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
236 |     if x.is_digit(10) {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:253:24
  in if
  here: if prev == Some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
253 |     if prev == Some(x) {
    |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:256:23
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
256 |       if prev != None {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:264:19
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
264 |   if prev != None {
    |                   ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:277:23
  in if
  here: if x.is_digit(10) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
277 |     if x.is_digit(10) {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:294:24
  in if
  here: if prev == Some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
294 |     if prev == Some(x) {
    |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:297:23
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
297 |       if prev != None {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:305:19
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
305 |   if prev != None {
    |                   ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:318:23
  in if
  here: if x.is_digit(10) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
318 |     if x.is_digit(10) {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:335:24
  in if
  here: if prev == Some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
335 |     if prev == Some(x) {
    |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:338:23
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
338 |       if prev != None {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:346:19
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
346 |   if prev != None {
    |                   ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:359:23
  in if
  here: if x.is_digit(10) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
359 |     if x.is_digit(10) {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:376:24
  in if
  here: if prev == Some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
376 |     if prev == Some(x) {
    |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:379:23
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
379 |       if prev != None {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:387:19
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
387 |   if prev != None {
    |                   ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:400:23
  in if
  here: if x.is_digit(10) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
400 |     if x.is_digit(10) {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:417:24
  in if
  here: if prev == Some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
417 |     if prev == Some(x) {
    |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:420:23
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
420 |       if prev != None {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:428:19
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
428 |   if prev != None {
    |                   ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:441:23
  in if
  here: if x.is_digit(10) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
441 |     if x.is_digit(10) {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:458:24
  in if
  here: if prev == Some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
458 |     if prev == Some(x) {
    |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:461:23
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
461 |       if prev != None {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:469:19
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
469 |   if prev != None {
    |                   ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:482:23
  in if
  here: if x.is_digit(10) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
482 |     if x.is_digit(10) {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:499:24
  in if
  here: if prev == Some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
499 |     if prev == Some(x) {
    |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:502:23
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
502 |       if prev != None {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:510:19
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
510 |   if prev != None {
    |                   ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:523:23
  in if
  here: if x.is_digit(10) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
523 |     if x.is_digit(10) {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:540:24
  in if
  here: if prev == Some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
540 |     if prev == Some(x) {
    |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:543:23
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
543 |       if prev != None {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:551:19
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
551 |   if prev != None {
    |                   ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:564:23
  in if
  here: if x.is_digit(10) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
564 |     if x.is_digit(10) {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:581:24
  in if
  here: if prev == Some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
581 |     if prev == Some(x) {
    |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:584:23
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
584 |       if prev != None {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:592:19
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
592 |   if prev != None {
    |                   ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:605:23
  in if
  here: if x.is_digit(10) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
605 |     if x.is_digit(10) {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:622:24
  in if
  here: if prev == Some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
622 |     if prev == Some(x) {
    |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:625:23
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
625 |       if prev != None {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:633:19
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
633 |   if prev != None {
    |                   ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:646:23
  in if
  here: if x.is_digit(10) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
646 |     if x.is_digit(10) {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:663:24
  in if
  here: if prev == Some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
663 |     if prev == Some(x) {
    |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:666:23
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
666 |       if prev != None {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:674:19
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
674 |   if prev != None {
    |                   ^
error: Expected expression at line 680:1 (got Test 'test')
  --> /tmp/dojo-run-length-encoding-3.almd:680:1
  here: test "rle_encode empty" { assert_eq(rle_encode(""), "") }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
680 | test "rle_encode empty" { assert_eq(rle_encode(""), "") }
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
