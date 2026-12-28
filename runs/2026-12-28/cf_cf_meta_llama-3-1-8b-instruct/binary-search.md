# binary-search

- **model**: `cf:@cf/meta/llama-3.1-8b-instruct`
- **state**: `measured`
- **success**: no
- **retries**: 3
- **category**: parse-error

## Attempts

### Attempt 1 (FAIL)

```almide
fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  let len = list.len(xs)
  if len == 0 then none
  else {
    let low = 0
    let high = len - 1
    let mid = (low + high) / 2
    let opt_mid = list.get(xs, mid)
    opt_mid ??
    if target == list.get(xs, mid) ?? default then some(mid)
    else if target < list.get(xs, mid) ?? default then binary_search(list.drop(xs, low + mid + 1), target)
    else binary_search(list.drop(xs, low), target)
  }
}
```

**Diagnostic:**

```
error[E038]: the ?? fallback is not on this line
  --> /tmp/dojo-binary-search-0.almd:9:13
  in ?? fallback
  here: opt_mid ??
  hint: Write the fallback on the same line as `??`; for a multiline fallback wrap the whole expression in parentheses with `??` trailing:
        (expr ??
          fallback)
  |
9 |     opt_mid ??
  |             ^^

1 error(s) found
FAILED: /tmp/dojo-binary-search-0.almd
  parse error: the ?? fallback is not on this line
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-binary-search-0.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (FAIL)

```almide
fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  let len = list.len(xs)
  if len == 0 then none
  else {
    let low = 0
    let high = len - 1
    let mid = (low + high) / 2
    let opt_mid = list.get(xs, mid)
    opt_mid ??
    (if target == opt_mid ?? default then some(mid)
     else if target < opt_mid ?? default then binary_search(list.drop(xs, low + mid + 1), target)
     else binary_search(list.drop(xs, low), target))
  }
}
```

**Diagnostic:**

```
error[E038]: the ?? fallback is not on this line
  --> /tmp/dojo-binary-search-1.almd:9:13
  in ?? fallback
  here: opt_mid ??
  hint: Write the fallback on the same line as `??`; for a multiline fallback wrap the whole expression in parentheses with `??` trailing:
        (expr ??
          fallback)
  |
9 |     opt_mid ??
  |             ^^

1 error(s) found
FAILED: /tmp/dojo-binary-search-1.almd
  parse error: the ?? fallback is not on this line
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-binary-search-1.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 3 (FAIL)

```almide
fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  let len = list.len(xs)
  if len == 0 then none
  else {
    let low = 0
    let high = len - 1
    let mid = (low + high) / 2
    let opt_mid = list.get(xs, mid)
    (opt_mid ??
      (if target == opt_mid ?? default then some(mid)
       else if target < opt_mid ?? default then binary_search(list.drop(xs, low + mid + 1), target)
       else binary_search(list.drop(xs, low), target)))
  }
}
```

**Diagnostic:**

```
error[E003]: undefined variable 'default'
  --> /tmp/dojo-binary-search-2.almd:10:32
  in variable default
  here: (if target == opt_mid ?? default then some(mid)
  hint: Check the variable name
   |
10 |       (if target == opt_mid ?? default then some(mid)
   |                                ^^^^^^^
error[E003]: undefined variable 'default'
  --> /tmp/dojo-binary-search-2.almd:11:36
  in variable default
  here: else if target < opt_mid ?? default then binary_search(list.drop(xs, low + mid + 1), target)
  hint: Check the variable name
   |
11 |        else if target < opt_mid ?? default then binary_search(list.drop(xs, low + mid + 1), target)
   |                                    ^^^^^^^
error[E001]: type mismatch in ?? fallback: expected Int but got Option[Int]
  --> /tmp/dojo-binary-search-2.almd:12:47
  in ?? fallback
  here: else binary_search(list.drop(xs, low), target)))
  hint: Fix the expression type or change the expected type
   |
12 |        else binary_search(list.drop(xs, low), target)))
   |                                               ^^^^^^
error[E001]: type mismatch in if branches: expected Option[Int] but got Int — Option[Int] is the declared return type, and the branch at line 3 produces it
  --> /tmp/dojo-binary-search-2.almd:9:5
  in if branches
  here: (opt_mid ??
  hint: The place holds an Option: write `some(...)` around the value, or `none` when there is none
  |
9 |     (opt_mid ??
  |     ^

4 error(s) found
FAILED: /tmp/dojo-binary-search-2.almd
Compile error for /tmp/dojo-binary-search-2.almd:
compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 4 (FAIL)

```almide
fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  let len = list.len(xs)
  if len == 0 then none
  else {
    let low = 0
    let high = len - 1
    let mid = (low + high) / 2
    let opt_mid = list.get(xs, mid)
    opt_mid match {
      some(mid_value) => {
        if target == mid_value then some(mid)
        else if target < mid_value then binary_search(list.drop(xs, low + mid + 1), target)
        else binary_search(list.drop(xs, low), target)
      }
      none => none
    }
  }
}
```

**Diagnostic:**

```
error: Expected expression at line 10:23 (got FatArrow '=>')
  --> /tmp/dojo-binary-search-3.almd:10:23
  here: some(mid_value) => {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
10 |       some(mid_value) => {
   |                       ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 18:1 (got RBrace '}')
  --> /tmp/dojo-binary-search-3.almd:18:1
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
18 | }
   | ^

2 error(s) found
FAILED: /tmp/dojo-binary-search-3.almd
  parse error: Expected expression at line 10:23 (got FatArrow '=>')
  parse error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 18:1 (got RBrace '}')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-binary-search-3.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
