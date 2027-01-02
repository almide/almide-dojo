# run-length-encoding

- **model**: `cf:@cf/meta/llama-3.1-8b-instruct`
- **state**: `measured`
- **success**: no
- **retries**: 3
- **category**: unknown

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
      prev = Some(x);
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
      prev = Some(x);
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
      prev = Some(x);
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
      prev = Some(x);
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
      prev = Some(x);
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
      prev = Some(x);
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
      prev = Some(x);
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
      prev = Some(x);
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
      prev = Some(x);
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
      prev = Some(x);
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
      prev = Some(x);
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
      prev = Some(x);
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
      prev = Some(x);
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
      prev = Some(x);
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
      prev = Some(x);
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
      prev = Some(x);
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
      prev = Some(x);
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
      prev = Some(x);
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
      prev = Some(x);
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
    if prev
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
  --> /tmp/dojo-run-length-encoding-3.almd:49:24
  in if
  here: if prev == Some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
49 |     if prev == Some(x) {
   |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:52:23
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
52 |       if prev != None {
   |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:60:19
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
60 |   if prev != None {
   |                   ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:73:23
  in if
  here: if x.is_digit(10) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
73 |     if x.is_digit(10) {
   |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:91:24
  in if
  here: if prev == Some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
91 |     if prev == Some(x) {
   |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:94:23
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
94 |       if prev != None {
   |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:102:19
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
102 |   if prev != None {
    |                   ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:115:23
  in if
  here: if x.is_digit(10) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
115 |     if x.is_digit(10) {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:133:24
  in if
  here: if prev == Some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
133 |     if prev == Some(x) {
    |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:136:23
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
136 |       if prev != None {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:144:19
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
144 |   if prev != None {
    |                   ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:157:23
  in if
  here: if x.is_digit(10) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
157 |     if x.is_digit(10) {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:175:24
  in if
  here: if prev == Some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
175 |     if prev == Some(x) {
    |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:178:23
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
178 |       if prev != None {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:186:19
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
186 |   if prev != None {
    |                   ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:199:23
  in if
  here: if x.is_digit(10) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
199 |     if x.is_digit(10) {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:217:24
  in if
  here: if prev == Some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
217 |     if prev == Some(x) {
    |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:220:23
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
220 |       if prev != None {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:228:19
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
228 |   if prev != None {
    |                   ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:241:23
  in if
  here: if x.is_digit(10) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
241 |     if x.is_digit(10) {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:259:24
  in if
  here: if prev == Some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
259 |     if prev == Some(x) {
    |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:262:23
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
262 |       if prev != None {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:270:19
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
270 |   if prev != None {
    |                   ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:283:23
  in if
  here: if x.is_digit(10) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
283 |     if x.is_digit(10) {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:301:24
  in if
  here: if prev == Some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
301 |     if prev == Some(x) {
    |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:304:23
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
304 |       if prev != None {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:312:19
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
312 |   if prev != None {
    |                   ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:325:23
  in if
  here: if x.is_digit(10) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
325 |     if x.is_digit(10) {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:343:24
  in if
  here: if prev == Some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
343 |     if prev == Some(x) {
    |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:346:23
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
346 |       if prev != None {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:354:19
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
354 |   if prev != None {
    |                   ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:367:23
  in if
  here: if x.is_digit(10) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
367 |     if x.is_digit(10) {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:385:24
  in if
  here: if prev == Some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
385 |     if prev == Some(x) {
    |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:388:23
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
388 |       if prev != None {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:396:19
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
396 |   if prev != None {
    |                   ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:409:23
  in if
  here: if x.is_digit(10) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
409 |     if x.is_digit(10) {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:427:24
  in if
  here: if prev == Some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
427 |     if prev == Some(x) {
    |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:430:23
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
430 |       if prev != None {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:438:19
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
438 |   if prev != None {
    |                   ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:451:23
  in if
  here: if x.is_digit(10) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
451 |     if x.is_digit(10) {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:469:24
  in if
  here: if prev == Some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
469 |     if prev == Some(x) {
    |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:472:23
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
472 |       if prev != None {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:480:19
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
480 |   if prev != None {
    |                   ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:493:23
  in if
  here: if x.is_digit(10) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
493 |     if x.is_digit(10) {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:511:24
  in if
  here: if prev == Some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
511 |     if prev == Some(x) {
    |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:514:23
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
514 |       if prev != None {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:522:19
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
522 |   if prev != None {
    |                   ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:535:23
  in if
  here: if x.is_digit(10) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
535 |     if x.is_digit(10) {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:553:24
  in if
  here: if prev == Some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
553 |     if prev == Some(x) {
    |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:556:23
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
556 |       if prev != None {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:564:19
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
564 |   if prev != None {
    |                   ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:577:23
  in if
  here: if x.is_digit(10) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
577 |     if x.is_digit(10) {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:595:24
  in if
  here: if prev == Some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
595 |     if prev == Some(x) {
    |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:598:23
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
598 |       if prev != None {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:606:19
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
606 |   if prev != None {
    |                   ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:619:23
  in if
  here: if x.is_digit(10) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
619 |     if x.is_digit(10) {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:637:24
  in if
  here: if prev == Some(x) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
637 |     if prev == Some(x) {
    |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:640:23
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
640 |       if prev != None {
    |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:648:19
  in if
  here: if prev != None {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
648 |   if prev != None {
    |                   ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:661:23
  in if
  here: if x.is_digit(10) {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
661 |     if x.is_digit(10) {
    |                       ^
error: if requires 'then' before its branch
  --> /tmp/dojo-run-length-encoding-3.almd:681:1
  in if
  here: test "rle_encode empty" { assert_eq(rle_encode(""), "") }
  hint: Write `if cond then a else b`; the branch may go on the next line after `then`.
  try:
      if x > 0 then 1 else 2
    |
681 | test "rle_encode empty" { assert_eq(rle_encode(""), "") }
    | ^^^^

65 error(s) found
FAILED: /tmp/dojo-run-length-encoding-3.almd
  parse error: if requires 'then', not a brace block
  parse error: if requires 'then', not a brace block
  parse error: if requires 'then', not a brace block
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-run-length-encoding-3.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
