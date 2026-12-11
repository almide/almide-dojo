# anagram-check

- **model**: `cf:@cf/meta/llama-3.1-8b-instruct`
- **state**: `measured`
- **success**: no
- **retries**: 3
- **category**: parse-error

## Attempts

### Attempt 1 (FAIL)

```almide
fn is_anagram(a: String, b: String) -> Bool = 
  list.sort(string.to_list(string.to_lower(a))) == 
  list.sort(string.to_list(string.to_lower(b)))
```

**Diagnostic:**

```
FAILED: /tmp/dojo-anagram-check-0.almd
  test: anagram with spaces
  at:   /tmp/dojo-anagram-check-0.almd:8
  expected: true
  found:    false

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (FAIL)

```almide
fn is_anagram(a: String, b: String) -> Bool = 
  list.sort(string.to_list(string.to_lower(a))) == 
  list.sort(string.to_list(string.to_lower(b)).filter(|x| x != " ")))
```

**Diagnostic:**

```
error: '|x|' closure syntax is not valid in Almide
  --> /tmp/dojo-anagram-check-1.almd:3:55
  in lambda
  here: list.sort(string.to_list(string.to_lower(b)).filter(|x| x != " ")))
  hint: Write a lambda as `(x) => expr`: list.map(xs, (x) => x + 1).
  try:
      (x) => x + 1
  |
3 |   list.sort(string.to_list(string.to_lower(b)).filter(|x| x != " ")))
  |                                                       ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 3:69 (got RParen ')')
  --> /tmp/dojo-anagram-check-1.almd:3:69
  here: list.sort(string.to_list(string.to_lower(b)).filter(|x| x != " ")))
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
  |
3 |   list.sort(string.to_list(string.to_lower(b)).filter(|x| x != " ")))
  |                                                                     ^

2 error(s) found
FAILED: /tmp/dojo-anagram-check-1.almd
  parse error: '|x|' closure syntax is not valid in Almide
  parse error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 3:69 (got RParen ')')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-anagram-check-1.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 3 (FAIL)

```almide
fn is_anagram(a: String, b: String) -> Bool = 
  list.sort(string.to_list(string.to_lower(a))) == 
  list.sort(string.to_list(string.to_lower(b)).filter((x) => x != " ")))
```

**Diagnostic:**

```
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 3:72 (got RParen ')')
  --> /tmp/dojo-anagram-check-2.almd:3:72
  here: list.sort(string.to_list(string.to_lower(b)).filter((x) => x != " ")))
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
  |
3 |   list.sort(string.to_list(string.to_lower(b)).filter((x) => x != " ")))
  |                                                                        ^

1 error(s) found
FAILED: /tmp/dojo-anagram-check-2.almd
  parse error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 3:72 (got RParen ')')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-anagram-check-2.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 4 (FAIL)

```almide
fn is_anagram(a: String, b: String) -> Bool = 
  list.sort(string.to_list(string.to_lower(a))) == 
  list.sort(string.to_list(string.to_lower(b)).filter((x) => x != " ")))
```

**Diagnostic:**

```
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 3:72 (got RParen ')')
  --> /tmp/dojo-anagram-check-3.almd:3:72
  here: list.sort(string.to_list(string.to_lower(b)).filter((x) => x != " ")))
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
  |
3 |   list.sort(string.to_list(string.to_lower(b)).filter((x) => x != " ")))
  |                                                                        ^

1 error(s) found
FAILED: /tmp/dojo-anagram-check-3.almd
  parse error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 3:72 (got RParen ')')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-anagram-check-3.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
