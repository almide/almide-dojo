# binary-search

- **model**: `cf:@cf/meta/llama-3.1-8b-instruct`
- **state**: `measured`
- **success**: no
- **retries**: 3
- **category**: unknown

## Attempts

### Attempt 1 (FAIL)

```almide
fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  let len = list.len(xs)
  if len == 0 then none
  else {
    let low = 0
    let high = len - 1
    let opt = list.binary_search(xs, target)
    opt ?? low
  }
}
```

**Diagnostic:**

```
error[E001]: type mismatch in if branches: expected Option[Int] but got Int — Option[Int] is the declared return type, and the branch at line 3 produces it
  --> /tmp/dojo-binary-search-0.almd:8:9
  in if branches
  here: opt ?? low
  hint: Both branches of `if/then/else` must have the same type
  |
8 |     opt ?? low
  |         ^^

1 error(s) found
FAILED: /tmp/dojo-binary-search-0.almd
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
    let opt = list.get(xs, mid)
    opt ?? mid
    if list.get(xs, mid) == some(target) then some(mid)
    else if target < list.get(xs, mid) ?? 0 then binary_search(list.drop(xs, mid + 1), target)
    else binary_search(list.drop(xs, 0), target)
  }
}
```

**Diagnostic:**

```
warning[E015]: fn 'binary_search' has the same signature as stdlib `list.binary_search`
  --> /tmp/dojo-binary-search-1.almd:1:1
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Only the name and signature were compared; equivalent behaviour is not established. Review `list.binary_search` before deciding whether it implements your intended operation.
  |
1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  | ^^
FAILED: /tmp/dojo-binary-search-1.almd
  trapped at: test: binary_search first ... 
  Error: assertion failed: assert_eq
    expected: some(0)
    found: none
    at: line 19
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-binary-search-1.almd:
  codegen produced invalid Rust — this is an Almide bug.
  Please file a minimal repro at https://github.com/almide/almide/issues
  
  --- rustc output (edited to hide generated paths) ---
  error[E0308]: mismatched types
      --> <generated.rs>:6134:17
       |
  6134 |                 match opt { Some(v) => v, None => mid, }
       |                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^- help: consider using a semicolon here
       |                 |
       |                 expected `()`, found `i64`
  
  
  error: could not compile `almide-generated` (bin "almide-generated" test) due to 1 previous error; 10 warnings emitted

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
    let opt = list.get(xs, mid)
    opt ?? mid
    if list.get(xs, mid) == some(target) then some(mid)
    else if target < list.get(xs, mid) ?? 0 then binary_search(list.drop(xs, mid + 1), target)
    else binary_search(list.drop(xs, 0), target)
  }
}
```

**Diagnostic:**

```
warning[E015]: fn 'binary_search' has the same signature as stdlib `list.binary_search`
  --> /tmp/dojo-binary-search-2.almd:1:1
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Only the name and signature were compared; equivalent behaviour is not established. Review `list.binary_search` before deciding whether it implements your intended operation.
  |
1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  | ^^
FAILED: /tmp/dojo-binary-search-2.almd
  trapped at: test: binary_search first ... 
  Error: assertion failed: assert_eq
    expected: some(0)
    found: none
    at: line 19
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-binary-search-2.almd:
  codegen produced invalid Rust — this is an Almide bug.
  Please file a minimal repro at https://github.com/almide/almide/issues
  
  --- rustc output (edited to hide generated paths) ---
  error[E0308]: mismatched types
      --> <generated.rs>:6134:17
       |
  6134 |                 match opt { Some(v) => v, None => mid, }
       |                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^- help: consider using a semicolon here
       |                 |
       |                 expected `()`, found `i64`
  
  
  error: could not compile `almide-generated` (bin "almide-generated" test) due to 1 previous error; 10 warnings emitted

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
    let opt = list.get(xs, mid)
    opt.map(|v| v) ?? mid
    if list.get(xs, mid) == some(target) then some(mid)
    else if target < list.get(xs, mid) ?? 0 then binary_search(list.drop(xs, mid + 1), target)
    else binary_search(list.drop(xs, 0), target)
  }
}
```

**Diagnostic:**

```
error: '|x|' closure syntax is not valid in Almide
  --> /tmp/dojo-binary-search-3.almd:9:13
  in lambda
  here: opt.map(|v| v) ?? mid
  hint: Write a lambda as `(x) => expr`: list.map(xs, (x) => x + 1).
  try:
      (x) => x + 1
  |
9 |     opt.map(|v| v) ?? mid
  |             ^

1 error(s) found
FAILED: /tmp/dojo-binary-search-3.almd
  parse error: '|x|' closure syntax is not valid in Almide
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-binary-search-3.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
