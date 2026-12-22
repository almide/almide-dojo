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
    let mid = (low + high) / 2
    let opt = list.get(xs, mid)
    opt ?? default
    if list.get(xs, mid) == target then some(mid)
    else if list.get(xs, mid) < target then binary_search(list.drop(xs, mid + 1), target)
    else binary_search(list.drop(xs, 0), target)
  }
}
```

**Diagnostic:**

```
error[E003]: undefined variable 'default'
  --> /tmp/dojo-binary-search-0.almd:9:12
  in variable default
  here: opt ?? default
  hint: Check the variable name
  |
9 |     opt ?? default
  |            ^^^^^^^
error[E037]: operator '==' compares Option[Int] with Int
  --> /tmp/dojo-binary-search-0.almd:10:29
  in operator ==
  here: if list.get(xs, mid) == target then some(mid)
  hint: Unwrap the Option operand first (`?? fallback`, or `match` on some/none) — or compare two Options
   |
10 |     if list.get(xs, mid) == target then some(mid)
   |                             ^^^^^^
error[E030]: operator '<' is not defined for Option[Int] — ordering applies to Int, Float, String, and Bool
  --> /tmp/dojo-binary-search-0.almd:11:33
  in operator <
  here: else if list.get(xs, mid) < target then binary_search(list.drop(xs, mid + 1), target)
  hint: Compare scalar fields explicitly, or use list.sort / list.min / list.max for ordered collections
   |
11 |     else if list.get(xs, mid) < target then binary_search(list.drop(xs, mid + 1), target)
   |                                 ^^^^^^
error[E037]: operator '<' compares Option[Int] with Int
  at line 11
  in operator <
  here: else if list.get(xs, mid) < target then binary_search(list.drop(xs, mid + 1), target)
  hint: A comparison relates two values of the same type, and nothing converts one side implicitly — convert one side explicitly (`int.to_string(n)`, `int.parse(s)`, `float.from(n)`, `<type>.from(x)` for a sized width), or compare the parts you mean
   |
11 |     else if list.get(xs, mid) < target then binary_search(list.drop(xs, mid + 1), target)
   |             ^
error[E042]: this statement discards a value of type `Int` — the statement does nothing
  --> /tmp/dojo-binary-search-0.almd:9:9
  in unused value
  here: opt ?? default
  hint: Nothing reads this `Int`, and the call is not declared `effect` and takes no `mut` parameter, so the statement does nothing. Use the value (a copy function returns the new value: `m = map.set(m, k, v)`), or discard it on purpose with `let _ = expr` (ADR-0050).
  |
9 |     opt ?? default
  |         ^^

5 error(s) found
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
    opt ?? 0
    if opt == some(target) then some(mid)
    else if opt == some(_) && int.from(opt.unwrap()) < target then binary_search(list.drop(xs, mid + 1), target)
    else binary_search(list.drop(xs, 0), target)
  }
}
```

**Diagnostic:**

```
error: '&&' is not valid in Almide
  --> /tmp/dojo-binary-search-1.almd:11:28
  in operator
  here: else if opt == some(_) && int.from(opt.unwrap()) < target then binary_search(list.drop(xs, mid + 1), target)
  hint: Use 'and' for logical AND. Example: if a and b then ...
  try:
      a and b
   |
11 |     else if opt == some(_) && int.from(opt.unwrap()) < target then binary_search(list.drop(xs, mid + 1), target)
   |                            ^^

1 error(s) found
FAILED: /tmp/dojo-binary-search-1.almd
  parse error: '&&' is not valid in Almide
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
    let opt = list.get(xs, mid)
    opt ?? 0
    if opt == some(target) then some(mid)
    else if opt == some(_) and int.from(opt.unwrap()) < target then binary_search(list.drop(xs, mid + 1), target)
    else binary_search(list.drop(xs, 0), target)
  }
}
```

**Diagnostic:**

```
error[E002]: undefined method 'unwrap' on option
  --> /tmp/dojo-binary-search-2.almd:11:41
  in method call .unwrap()
  here: else if opt == some(_) and int.from(opt.unwrap()) < target then binary_search(list.drop(xs, mid + 1), target)
  hint: Almide doesn't use method-call syntax. Write `option.<fn>(x)` (or `x |> option.<fn>`) — there is no method `unwrap` on `option`. Run `almide explain E002` for examples.
   |
11 |     else if opt == some(_) and int.from(opt.unwrap()) < target then binary_search(list.drop(xs, mid + 1), target)
   |                                         ^^^^^^^^^^^^
error[E042]: this statement discards a value of type `Int` — the statement does nothing
  --> /tmp/dojo-binary-search-2.almd:9:9
  in unused value
  here: opt ?? 0
  hint: Nothing reads this `Int`, and the call is not declared `effect` and takes no `mut` parameter, so the statement does nothing. Use the value (a copy function returns the new value: `m = map.set(m, k, v)`), or discard it on purpose with `let _ = expr` (ADR-0050).
  |
9 |     opt ?? 0
  |         ^^

2 error(s) found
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
    let opt = list.get(xs, mid)
    let mid_value = opt ?? 0
    if opt == some(target) then some(mid)
    else if opt == some(_) and int.from(mid_value) < target then binary_search(list.drop(xs, mid + 1), target)
    else binary_search(list.drop(xs, 0), target)
  }
}
```

**Diagnostic:**

```
warning[E015]: fn 'binary_search' has the same signature as stdlib `list.binary_search`
  --> /tmp/dojo-binary-search-3.almd:1:1
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Only the name and signature were compared; equivalent behaviour is not established. Review `list.binary_search` before deciding whether it implements your intended operation.
  |
1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  | ^^
FAILED: /tmp/dojo-binary-search-3.almd
  test: binary_search first
  at:   /tmp/dojo-binary-search-3.almd:11
  error: not yet implemented: hole at line 11
  test: binary_search last
  at:   /tmp/dojo-binary-search-3.almd:11
  error: not yet implemented: hole at line 11
  test: binary_search not found high
  at:   /tmp/dojo-binary-search-3.almd:11
  error: not yet implemented: hole at line 11
  test: binary_search not found low
  at:   /tmp/dojo-binary-search-3.almd:11
  error: not yet implemented: hole at line 11
  test: binary_search not found mid
  at:   /tmp/dojo-binary-search-3.almd:11
  error: not yet implemented: hole at line 11
  test: binary_search single not found
  at:   /tmp/dojo-binary-search-3.almd:11
  error: not yet implemented: hole at line 11

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
