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
    if let Some(p) = prev {
      if p == x {
        count += 1;
      } else {
        if count > 0 {
          result += int.to_string(count);
          result += string.from_codepoint(p);
        }
        count = 1;
      }
    } else {
      count = 1;
    }
    prev = Some(x);
  }
  if count > 0 {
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
    if let Some(p) = prev {
      if int.parse(x).unwrap() == count + 48 {
        result += string.from_codepoint(p);
        count += 1;
      } else {
        result += string.from_codepoint(p);
        count = 1;
      }
    } else {
      count = 1;
    }
    prev = Some(x);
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
error: `let` here takes the payload's name, not a pattern at line 7:12
  --> /tmp/dojo-run-length-encoding-0.almd:7:12
  here: if let Some(p) = prev {
  hint: It unwraps the value itself. Write the name alone: `if let p = value { ... } else { ... }`.
  |
7 |     if let Some(p) = prev {
  |            ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-0.almd:8:17
  in if
  here: if p == x {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
  |
8 |       if p == x {
  |                 ^
error: Almide has no compound assignment
  --> /tmp/dojo-run-length-encoding-0.almd:9:16
  in assignment
  here: count += 1;
  hint: Write the target on both sides: `count = count + ...`.
  |
9 |         count += 1;
  |                ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-0.almd:11:22
  in if
  here: if count > 0 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
11 |         if count > 0 {
   |                      ^
error: Almide has no compound assignment
  --> /tmp/dojo-run-length-encoding-0.almd:12:19
  in assignment
  here: result += int.to_string(count);
  hint: Write the target on both sides: `result = result + ...`.
   |
12 |           result += int.to_string(count);
   |                   ^
error: Almide has no compound assignment
  --> /tmp/dojo-run-length-encoding-0.almd:13:19
  in assignment
  here: result += string.from_codepoint(p);
  hint: Write the target on both sides: `result = result + ...`.
   |
13 |           result += string.from_codepoint(p);
   |                   ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 17:7 (got Else 'else')
  --> /tmp/dojo-run-length-encoding-0.almd:17:7
  here: } else {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
17 |     } else {
   |       ^
error: Missing '=' before function body
  --> /tmp/dojo-run-length-encoding-0.almd:29:36
  in fn
  here: fn rle_decode(s: String) -> String {
  hint: Almide requires '=' before the body. Write: fn rle_decode(...) -> Type = { ... }
   |
29 | fn rle_decode(s: String) -> String {
   |                                    ^
error: 'let mut' is not valid in Almide
  --> /tmp/dojo-run-length-encoding-0.almd:31:7
  in let mut
  here: let mut result = String::new();
  hint: Use 'var' for mutable variables. Example: var x = 0
  try:
      var x = 0
   |
31 |   let mut result = String::new();
   |       ^^^
error: '::' is not valid in Almide at line 31:26
  --> /tmp/dojo-run-length-encoding-0.almd:31:26
  here: let mut result = String::new();
  hint: Almide uses '.' for module access, not '::'. Write `list.map(...)` instead of `list::map(...)`
   |
31 |   let mut result = String::new();
   |                          ^
error: 'let mut' is not valid in Almide
  --> /tmp/dojo-run-length-encoding-0.almd:32:7
  in let mut
  here: let mut count = 0;
  hint: Use 'var' for mutable variables. Example: var x = 0
  try:
      var x = 0
   |
32 |   let mut count = 0;
   |       ^^^
error: 'let mut' is not valid in Almide
  --> /tmp/dojo-run-length-encoding-0.almd:33:7
  in let mut
  here: let mut prev = None;
  hint: Use 'var' for mutable variables. Example: var x = 0
  try:
      var x = 0
   |
33 |   let mut prev = None;
   |       ^^^
error: `let` here takes the payload's name, not a pattern at line 35:12
  --> /tmp/dojo-run-length-encoding-0.almd:35:12
  here: if let Some(p) = prev {
  hint: It unwraps the value itself. Write the name alone: `if let p = value { ... } else { ... }`.
   |
35 |     if let Some(p) = prev {
   |            ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-0.almd:36:46
  in if
  here: if int.parse(x).unwrap() == count + 48 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
36 |       if int.parse(x).unwrap() == count + 48 {
   |                                              ^
error: Almide has no compound assignment
  --> /tmp/dojo-run-length-encoding-0.almd:37:17
  in assignment
  here: result += string.from_codepoint(p);
  hint: Write the target on both sides: `result = result + ...`.
   |
37 |         result += string.from_codepoint(p);
   |                 ^
error: Almide has no compound assignment
  --> /tmp/dojo-run-length-encoding-0.almd:38:16
  in assignment
  here: count += 1;
  hint: Write the target on both sides: `count = count + ...`.
   |
38 |         count += 1;
   |                ^
error: Almide has no compound assignment
  --> /tmp/dojo-run-length-encoding-0.almd:40:17
  in assignment
  here: result += string.from_codepoint(p);
  hint: Write the target on both sides: `result = result + ...`.
   |
40 |         result += string.from_codepoint(p);
   |                 ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 43:7 (got Else 'else')
  --> /tmp/dojo-run-length-encoding-0.almd:43:7
  here: } else {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
43 |     } else {
   |       ^

23 error(s) found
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
    if let Some(p) = prev {
      if p == x {
        count += 1;
      } else {
        if count > 0 {
          result = result + int.to_string(count);
          result = result + string.from_codepoint(p);
        }
        count = 1;
      }
    } else {
      count = 1;
    }
    prev = Some(x);
  }
  if count > 0 {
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
    if let Some(p) = prev {
      if int.parse(x).unwrap() == count + 48 {
        result = result + string.from_codepoint(p);
        count += 1;
      } else {
        result = result + string.from_codepoint(p);
        count = 1;
      }
    } else {
      count = 1;
    }
    prev = Some(x);
  }
  result
}
```

**Diagnostic:**

```
error: `let` here takes the payload's name, not a pattern at line 7:12
  --> /tmp/dojo-run-length-encoding-1.almd:7:12
  here: if let Some(p) = prev {
  hint: It unwraps the value itself. Write the name alone: `if let p = value { ... } else { ... }`.
  |
7 |     if let Some(p) = prev {
  |            ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-1.almd:8:17
  in if
  here: if p == x {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
  |
8 |       if p == x {
  |                 ^
error: Almide has no compound assignment
  --> /tmp/dojo-run-length-encoding-1.almd:9:16
  in assignment
  here: count += 1;
  hint: Write the target on both sides: `count = count + ...`.
  |
9 |         count += 1;
  |                ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-1.almd:11:22
  in if
  here: if count > 0 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
11 |         if count > 0 {
   |                      ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 17:7 (got Else 'else')
  --> /tmp/dojo-run-length-encoding-1.almd:17:7
  here: } else {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
17 |     } else {
   |       ^
error: `let` here takes the payload's name, not a pattern at line 35:12
  --> /tmp/dojo-run-length-encoding-1.almd:35:12
  here: if let Some(p) = prev {
  hint: It unwraps the value itself. Write the name alone: `if let p = value { ... } else { ... }`.
   |
35 |     if let Some(p) = prev {
   |            ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-1.almd:36:46
  in if
  here: if int.parse(x).unwrap() == count + 48 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
36 |       if int.parse(x).unwrap() == count + 48 {
   |                                              ^
error: Almide has no compound assignment
  --> /tmp/dojo-run-length-encoding-1.almd:38:16
  in assignment
  here: count += 1;
  hint: Write the target on both sides: `count = count + ...`.
   |
38 |         count += 1;
   |                ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 43:7 (got Else 'else')
  --> /tmp/dojo-run-length-encoding-1.almd:43:7
  here: } else {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
43 |     } else {
   |       ^

9 error(s) found
FAILED: /tmp/dojo-run-length-encoding-1.almd
  parse error: `let` here takes the payload's name, not a pattern at line 7:12
  parse error: if requires 'then', not a brace block
  parse error: Almide has no compound assignment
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
    if let p = prev {
      if p == x {
        count = count + 1;
      } else {
        if count > 0 {
          result = result + int.to_string(count);
          result = result + string.from_codepoint(p);
        }
        count = 1;
      }
    } else {
      count = 1;
    }
    prev = Some(x);
  }
  if count > 0 {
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
    if let p = prev {
      if int.parse(x).unwrap() == count + 48 {
        result = result + string.from_codepoint(p);
        count = count + 1;
      } else {
        result = result + string.from_codepoint(p);
        count = 1;
      }
    } else {
      count = 1;
    }
    prev = Some(x);
  }
  result
}
```

**Diagnostic:**

```
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-2.almd:8:17
  in if
  here: if p == x {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
  |
8 |       if p == x {
  |                 ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-2.almd:11:22
  in if
  here: if count > 0 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
11 |         if count > 0 {
   |                      ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-2.almd:22:16
  in if
  here: if count > 0 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
22 |   if count > 0 {
   |                ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-2.almd:36:46
  in if
  here: if int.parse(x).unwrap() == count + 48 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
36 |       if int.parse(x).unwrap() == count + 48 {
   |                                              ^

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
    if let p = prev {
      if p == x {
        count = count + 1;
      } else {
        if count > 0 {
          result = result + int.to_string(count);
          result = result + string.from_codepoint(p);
        }
        count = 1;
      }
    } else {
      count = 1;
    }
    prev = Some(x);
  }
  if count > 0 {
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
    if let p = prev {
      if int.parse(x).unwrap() == count + 48 {
        result = result + string.from_codepoint(p);
        count = count + 1;
      } else {
        result = result + string.from_codepoint(p);
        count = 1;
      }
    } else {
      count = 1;
    }
    prev = Some(x);
  }
  result
}

fn rle_encode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = None;
  for x in xs {
    if let p = prev {
      if p == x {
        count = count + 1;
      } else {
        if count > 0 {
          result = result + int.to_string(count);
          result = result + string.from_codepoint(p);
        }
        count = 1;
      }
    } else {
      count = 1;
    }
    prev = Some(x);
  }
  if count > 0 {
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
    if let p = prev {
      if int.parse(x).unwrap() == count + 48 {
        result = result + string.from_codepoint(p);
        count = count + 1;
      } else {
        result = result + string.from_codepoint(p);
        count = 1;
      }
    } else {
      count = 1;
    }
    prev = Some(x);
  }
  result
}

fn rle_encode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = None;
  for x in xs {
    if let p = prev {
      if p == x {
        count = count + 1;
      } else {
        if count > 0 {
          result = result + int.to_string(count);
          result = result + string.from_codepoint(p);
        }
        count = 1;
      }
    } else {
      count = 1;
    }
    prev = Some(x);
  }
  if count > 0 {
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
    if let p = prev {
      if int.parse(x).unwrap() == count + 48 {
        result = result + string.from_codepoint(p);
        count = count + 1;
      } else {
        result = result + string.from_codepoint(p);
        count = 1;
      }
    } else {
      count = 1;
    }
    prev = Some(x);
  }
  result
}

fn rle_encode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = None;
  for x in xs {
    if let p = prev {
      if p == x {
        count = count + 1;
      } else {
        if count > 0 {
          result = result + int.to_string(count);
          result = result + string.from_codepoint(p);
        }
        count = 1;
      }
    } else {
      count = 1;
    }
    prev = Some(x);
  }
  if count > 0 {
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
    if let p = prev {
      if int.parse(x).unwrap() == count + 48 {
        result = result + string.from_codepoint(p);
        count = count + 1;
      } else {
        result = result + string.from_codepoint(p);
        count = 1;
      }
    } else {
      count = 1;
    }
    prev = Some(x);
  }
  result
}

fn rle_encode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = None;
  for x in xs {
    if let p = prev {
      if p == x {
        count = count + 1;
      } else {
        if count > 0 {
          result = result + int.to_string(count);
          result = result + string.from_codepoint(p);
        }
        count = 1;
      }
    } else {
      count = 1;
    }
    prev = Some(x);
  }
  if count > 0 {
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
    if let p = prev {
      if int.parse(x).unwrap() == count + 48 {
        result = result + string.from_codepoint(p);
        count = count + 1;
      } else {
        result = result + string.from_codepoint(p);
        count = 1;
      }
    } else {
      count = 1;
    }
    prev = Some(x);
  }
  result
}

fn rle_encode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = None;
  for x in xs {
    if let p = prev {
      if p == x {
        count = count + 1;
      } else {
        if count > 0 {
          result = result + int.to_string(count);
          result = result + string.from_codepoint(p);
        }
        count = 1;
      }
    } else {
      count = 1;
    }
    prev = Some(x);
  }
  if count > 0 {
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
    if let p = prev {
      if int.parse(x).unwrap() == count + 48 {
        result = result + string.from_codepoint(p);
        count = count + 1;
      } else {
        result = result + string.from_codepoint(p);
        count = 1;
      }
    } else {
      count = 1;
    }
    prev = Some(x);
  }
  result
}

fn rle_encode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = None;
  for x in xs {
    if let p = prev {
      if p == x {
        count = count + 1;
      } else {
        if count > 0 {
          result = result + int.to_string(count);
          result = result + string.from_codepoint(p);
        }
        count = 1;
      }
    } else {
      count = 1;
    }
    prev = Some(x);
  }
  if count > 0 {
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
    if let p = prev {
      if int.parse(x).unwrap() == count + 48 {
        result = result + string.from_codepoint(p);
        count = count + 1;
      } else {
        result = result + string.from_codepoint(p);
        count = 1;
      }
    } else {
      count = 1;
    }
    prev = Some(x);
  }
  result
}

fn rle_encode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = None;
  for x in xs {
    if let p = prev {
      if p == x {
        count = count + 1;
      } else {
        if count > 0 {
          result = result + int.to_string(count);
          result = result + string.from_codepoint(p);
        }
        count = 1;
      }
    } else {
      count = 1;
    }
    prev = Some(x);
  }
  if count > 0 {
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
    if let p = prev {
      if int.parse(x).unwrap() == count + 48 {
        result = result + string.from_codepoint(p);
        count = count + 1;
      } else {
        result = result + string.from_codepoint(p);
        count = 1;
      }
    } else {
      count = 1;
    }
    prev = Some(x);
  }
  result
}

fn rle_encode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = None;
  for x in xs {
    if let p = prev {
      if p == x {
        count = count + 1;
      } else {
        if count > 0 {
          result = result + int.to_string(count);
          result = result + string.from_codepoint(p);
        }
        count = 1;
      }
    } else {
      count = 1;
    }
    prev = Some(x);
  }
  if count > 0 {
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
    if let p = prev {
      if int.parse(x).unwrap() == count + 48 {
        result = result + string.from_codepoint(p);
        count = count + 1;
      } else {
        result = result + string.from_codepoint(p);
        count = 1;
      }
    } else {
      count = 1;
    }
    prev = Some(x);
  }
  result
}

fn rle_encode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = None;
  for x in xs {
    if let p = prev {
      if p == x {
        count = count + 1;
      } else {
        if count > 0 {
          result = result + int.to_string(count);
          result = result + string.from_codepoint(p);
        }
        count = 1;
      }
    } else {
      count = 1;
    }
    prev = Some(x);
  }
  if count > 0 {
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
    if let p = prev {
      if int.parse(x).unwrap() == count + 48 {
        result = result + string.from_codepoint(p);
        count = count + 1;
      } else {
        result = result + string.from_codepoint(p);
        count = 1;
      }
    } else {
      count = 1;
    }
    prev = Some(x);
  }
  result
}

fn rle_encode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = None;
  for x in xs {
    if let p = prev {
      if p == x {
        count = count + 1;
      } else {
        if count > 0 {
          result = result + int.to_string(count);
          result = result + string.from_codepoint(p);
        }
        count = 1;
      }
    } else {
      count = 1;
    }
    prev = Some(x);
  }
  if count > 0 {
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
    if let p = prev {
      if int.parse(x).unwrap() == count + 48 {
        result = result + string.from_codepoint(p);
        count = count + 1;
      } else {
        result = result + string.from_codepoint(p);
        count = 1;
      }
    } else {
      count = 1;
    }
    prev = Some(x);
  }
  result
}

fn rle_encode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = None;
  for x in xs {
    if let p = prev {
      if p == x {
        count = count + 1;
      } else {
        if count > 0 {
          result = result + int.to_string(count);
          result = result + string.from_codepoint(p);
        }
        count = 1;
      }
    } else {
      count = 1;
    }
    prev = Some(x);
  }
  if count > 0 {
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
    if let p = prev {
      if int.parse(x).unwrap() == count + 48 {
        result = result + string.from_codepoint(p);
        count = count + 1;
      } else {
        result = result + string.from_codepoint(p);
        count = 1;
      }
    } else {
      count = 1;
    }
    prev = Some(x);
  }
  result
}

fn rle_encode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = None;
  for x in xs {
    if let p = prev {
      if p == x {
        count = count + 1;
      } else {
        if count > 0 {
          result = result + int.to_string(count);
          result = result + string.from_codepoint(p);
        }
        count = 1;
      }
    } else {
      count = 1;
    }
    prev = Some(x);
  }
  if count > 0 {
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
    if let p = prev {
      if int.parse(x).unwrap() == count + 48 {
        result = result + string.from_codepoint(p);
        count = count + 1;
      } else {
        result = result + string.from_codepoint(p);
        count = 1;
      }
    } else {
      count = 1;
    }
    prev = Some(x);
  }
  result
}

fn rle_encode(s: String) -> String = {
  let xs = string.to_list(s);
  var result = "";
  var count = 0;
  var prev = None;
  for x in xs {
    if let p = prev {
      if p == x {
        count = count + 1;
      } else {
        if count > 0 {
          result = result + int.to_string(count);
          result = result + string.from_codepoint(p);
        }
        count = 1;
      }
    } else {
      count = 1;
    }
    prev = Some(x);
  }
  if count > 0 {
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
    if let p = prev {
      if int.parse(x).unwrap() == count + 48 {
        result = result + string.from_codepoint(p);
        count = count + 1;
      } else {
        result = result + string.from_codepoint
```

**Diagnostic:**

```
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:8:17
  in if
  here: if p == x {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
  |
8 |       if p == x {
  |                 ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:11:22
  in if
  here: if count > 0 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
11 |         if count > 0 {
   |                      ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:22:16
  in if
  here: if count > 0 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
22 |   if count > 0 {
   |                ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:36:46
  in if
  here: if int.parse(x).unwrap() == count + 48 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
36 |       if int.parse(x).unwrap() == count + 48 {
   |                                              ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:58:17
  in if
  here: if p == x {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
58 |       if p == x {
   |                 ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:61:22
  in if
  here: if count > 0 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
61 |         if count > 0 {
   |                      ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:72:16
  in if
  here: if count > 0 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
72 |   if count > 0 {
   |                ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:86:46
  in if
  here: if int.parse(x).unwrap() == count + 48 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
86 |       if int.parse(x).unwrap() == count + 48 {
   |                                              ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:108:17
  in if
  here: if p == x {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
108 |       if p == x {
    |                 ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:111:22
  in if
  here: if count > 0 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
111 |         if count > 0 {
    |                      ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:122:16
  in if
  here: if count > 0 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
122 |   if count > 0 {
    |                ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:136:46
  in if
  here: if int.parse(x).unwrap() == count + 48 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
136 |       if int.parse(x).unwrap() == count + 48 {
    |                                              ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:158:17
  in if
  here: if p == x {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
158 |       if p == x {
    |                 ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:161:22
  in if
  here: if count > 0 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
161 |         if count > 0 {
    |                      ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:172:16
  in if
  here: if count > 0 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
172 |   if count > 0 {
    |                ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:186:46
  in if
  here: if int.parse(x).unwrap() == count + 48 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
186 |       if int.parse(x).unwrap() == count + 48 {
    |                                              ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:208:17
  in if
  here: if p == x {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
208 |       if p == x {
    |                 ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:211:22
  in if
  here: if count > 0 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
211 |         if count > 0 {
    |                      ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:222:16
  in if
  here: if count > 0 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
222 |   if count > 0 {
    |                ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:236:46
  in if
  here: if int.parse(x).unwrap() == count + 48 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
236 |       if int.parse(x).unwrap() == count + 48 {
    |                                              ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:258:17
  in if
  here: if p == x {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
258 |       if p == x {
    |                 ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:261:22
  in if
  here: if count > 0 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
261 |         if count > 0 {
    |                      ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:272:16
  in if
  here: if count > 0 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
272 |   if count > 0 {
    |                ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:286:46
  in if
  here: if int.parse(x).unwrap() == count + 48 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
286 |       if int.parse(x).unwrap() == count + 48 {
    |                                              ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:308:17
  in if
  here: if p == x {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
308 |       if p == x {
    |                 ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:311:22
  in if
  here: if count > 0 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
311 |         if count > 0 {
    |                      ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:322:16
  in if
  here: if count > 0 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
322 |   if count > 0 {
    |                ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:336:46
  in if
  here: if int.parse(x).unwrap() == count + 48 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
336 |       if int.parse(x).unwrap() == count + 48 {
    |                                              ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:358:17
  in if
  here: if p == x {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
358 |       if p == x {
    |                 ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:361:22
  in if
  here: if count > 0 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
361 |         if count > 0 {
    |                      ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:372:16
  in if
  here: if count > 0 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
372 |   if count > 0 {
    |                ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:386:46
  in if
  here: if int.parse(x).unwrap() == count + 48 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
386 |       if int.parse(x).unwrap() == count + 48 {
    |                                              ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:408:17
  in if
  here: if p == x {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
408 |       if p == x {
    |                 ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:411:22
  in if
  here: if count > 0 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
411 |         if count > 0 {
    |                      ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:422:16
  in if
  here: if count > 0 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
422 |   if count > 0 {
    |                ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:436:46
  in if
  here: if int.parse(x).unwrap() == count + 48 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
436 |       if int.parse(x).unwrap() == count + 48 {
    |                                              ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:458:17
  in if
  here: if p == x {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
458 |       if p == x {
    |                 ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:461:22
  in if
  here: if count > 0 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
461 |         if count > 0 {
    |                      ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:472:16
  in if
  here: if count > 0 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
472 |   if count > 0 {
    |                ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:486:46
  in if
  here: if int.parse(x).unwrap() == count + 48 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
486 |       if int.parse(x).unwrap() == count + 48 {
    |                                              ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:508:17
  in if
  here: if p == x {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
508 |       if p == x {
    |                 ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:511:22
  in if
  here: if count > 0 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
511 |         if count > 0 {
    |                      ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:522:16
  in if
  here: if count > 0 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
522 |   if count > 0 {
    |                ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:536:46
  in if
  here: if int.parse(x).unwrap() == count + 48 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
536 |       if int.parse(x).unwrap() == count + 48 {
    |                                              ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:558:17
  in if
  here: if p == x {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
558 |       if p == x {
    |                 ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:561:22
  in if
  here: if count > 0 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
561 |         if count > 0 {
    |                      ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:572:16
  in if
  here: if count > 0 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
572 |   if count > 0 {
    |                ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:586:46
  in if
  here: if int.parse(x).unwrap() == count + 48 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
586 |       if int.parse(x).unwrap() == count + 48 {
    |                                              ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:608:17
  in if
  here: if p == x {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
608 |       if p == x {
    |                 ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:611:22
  in if
  here: if count > 0 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
611 |         if count > 0 {
    |                      ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:622:16
  in if
  here: if count > 0 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
622 |   if count > 0 {
    |                ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:636:46
  in if
  here: if int.parse(x).unwrap() == count + 48 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
636 |       if int.parse(x).unwrap() == count + 48 {
    |                                              ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:658:17
  in if
  here: if p == x {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
658 |       if p == x {
    |                 ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:661:22
  in if
  here: if count > 0 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
661 |         if count > 0 {
    |                      ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:672:16
  in if
  here: if count > 0 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
672 |   if count > 0 {
    |                ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-run-length-encoding-3.almd:686:46
  in if
  here: if int.parse(x).unwrap() == count + 48 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
686 |       if int.parse(x).unwrap() == count + 48 {
    |                                              ^
error: Expected expression at line 692:1 (got Test 'test')
  --> /tmp/dojo-run-length-encoding-3.almd:692:1
  here: test "rle_encode empty" { assert_eq(rle_encode(""), "") }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
692 | test "rle_encode empty" { assert_eq(rle_encode(""), "") }
    | ^
error: Expected expression at line 693:1 (got Test 'test')
  --> /tmp/dojo-run-length-encoding-3.almd:693:1
  here: test "rle_encode single char" { assert_eq(rle_encode("a"), "1a") }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
693 | test "rle_encode single char" { assert_eq(rle_encode("a"), "1a") }
    | ^

58 error(s) found
FAILED: /tmp/dojo-run-length-encoding-3.almd
  parse error: if requires 'then', not a brace block
  parse error: if requires 'then', not a brace block
  parse error: if requires 'then', not a brace block
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-run-length-encoding-3.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
