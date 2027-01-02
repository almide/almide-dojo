# binary-search

- **model**: `cf:@cf/meta/llama-3.1-8b-instruct`
- **state**: `measured`
- **success**: no
- **retries**: 3
- **category**: compile-error
- **diagnostic code**: `E038`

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
    if list.get(xs, mid) == target then some(mid)
    else if target < list.get(xs, mid) ?? 0 then binary_search(list.drop(xs, low + 1), target)
    else binary_search(list.drop(xs, mid + 1), target)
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
    (if list.get(xs, mid) == target then some(mid)
     else if target < list.get(xs, mid) ?? 0 then binary_search(list.drop(xs, low + 1), target)
     else binary_search(list.drop(xs, mid + 1), target))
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
    opt_mid ??
    (if opt_mid == target then some(mid)
     else if target < opt_mid ?? 0 then binary_search(list.drop(xs, low + 1), target)
     else binary_search(list.drop(xs, mid + 1), target))
  }
}
```

**Diagnostic:**

```
error[E038]: the ?? fallback is not on this line
  --> /tmp/dojo-binary-search-2.almd:9:13
  in ?? fallback
  here: opt_mid ??
  hint: Write the fallback on the same line as `??`; for a multiline fallback wrap the whole expression in parentheses with `??` trailing:
        (expr ??
          fallback)
  |
9 |     opt_mid ??
  |             ^^

1 error(s) found
FAILED: /tmp/dojo-binary-search-2.almd
  parse error: the ?? fallback is not on this line
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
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
    opt_mid ??
    (if opt_mid == target then some(mid)
     else if target < opt_mid ?? 0 then binary_search(list.drop(xs, low + 1), target)
     else binary_search(list.drop(xs, mid + 1), target))
  }
}
```

**Diagnostic:**

```
error[E038]: the ?? fallback is not on this line
  --> /tmp/dojo-binary-search-3.almd:9:13
  in ?? fallback
  here: opt_mid ??
  hint: Write the fallback on the same line as `??`; for a multiline fallback wrap the whole expression in parentheses with `??` trailing:
        (expr ??
          fallback)
  |
9 |     opt_mid ??
  |             ^^

1 error(s) found
FAILED: /tmp/dojo-binary-search-3.almd
  parse error: the ?? fallback is not on this line
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-binary-search-3.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
